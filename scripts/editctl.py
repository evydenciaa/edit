"""Read-only source inventory and starter validations. Python 3.10+, stdlib only."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

VIDEO = {".mp4", ".mov", ".mxf", ".mkv", ".avi", ".mts", ".m2ts", ".webm"}
PHOTO = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".nef", ".arw", ".cr2", ".cr3"}
SKILLS = {"edit-preflight-ingest", "edit-vision-culling", "edit-multicam-sync",
          "edit-cinematic-story", "edit-ai-score", "edit-premiere-render", "edit-qa-handoff"}


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def overlap(a: Path, b: Path) -> bool:
    a, b = a.resolve(), b.resolve()
    return a == b or a in b.parents or b in a.parents


def is_link(p: Path) -> bool:
    # is_junction exists on Python 3.12+. Older Windows Python uses reparse bit.
    if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
        return True
    if os.name == "nt":
        return bool(getattr(p.lstat(), "st_file_attributes", 0) & 0x400)
    return False


def validate_config(data, *, require_sources=False):
    if data.get("schema_version") != 1:
        raise ValueError("Expected schema_version=1")
    work = Path(data["work_root"]).expanduser()
    if not work.is_absolute():
        raise ValueError("work_root must be absolute")
    repo = Path(__file__).resolve().parents[1]
    if overlap(work, repo):
        raise ValueError("work_root must be separate from repository (privacy)")
    sources = []
    cameras = set()
    for spec in data["source_roots"]:
        camera = spec["camera"]
        p = Path(spec["path"]).expanduser()
        if not camera or camera in cameras or not p.is_absolute():
            raise ValueError("Unique camera and absolute source path required")
        cameras.add(camera)
        if overlap(p, work) or overlap(p, repo) or any(overlap(p, q) for _, q in sources):
            raise ValueError("Sources, work root and repo must be mutually disjoint")
        if require_sources and (not p.is_dir() or is_link(p)):
            raise ValueError(f"Unavailable or linked source: {camera}")
        sources.append((camera, p))
    if len(sources) < 2:
        raise ValueError("At least two different camera sources expected")
    # Refuse redirection in the write path, including an existing junction.
    for entry in (work, *work.parents):
        if entry.exists() and is_link(entry):
            raise ValueError("Linked/junction workspace path not allowed")
    return work.resolve(), sources


def write_report(work: Path, name: str, payload):
    if Path(name).name != name:
        raise ValueError("Report must be a basename")
    work.mkdir(parents=True, exist_ok=True)
    target = work / name
    if target.exists() and is_link(target):
        raise ValueError("Linked report path not allowed")
    fd, tmp = tempfile.mkstemp(prefix=".editctl-", suffix=".tmp", dir=work)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as file:
            json.dump(payload, file, indent=2, ensure_ascii=False)
            file.write("\n")
        os.replace(tmp, target)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return target


def command(args, timeout=30):
    try:
        proc = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout, check=False)
        return {"ok": proc.returncode == 0, "returncode": proc.returncode,
                "stdout": proc.stdout, "stderr": proc.stderr}
    except (OSError, subprocess.TimeoutExpired) as err:
        return {"ok": False, "error": str(err), "stdout": "", "stderr": ""}


def doctor(data):
    work, roots = validate_config(data)
    checks = {}
    for name, executable, flag in [
        ("ffmpeg", data.get("ffmpeg", "ffmpeg"), "-version"),
        ("ffprobe", data.get("ffprobe", "ffprobe"), "-version"),
        ("node", "node", "--version"), ("codex", "codex", "--version")]:
        # Direct executable only; never shell=True or run an unverified installer.
        result = command([executable, flag])
        checks[name] = {"ok": result["ok"], "path": shutil.which(executable),
                        "version": result["stdout"].splitlines()[:1], "error": result.get("error")}
    gpu = command(["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"])
    ff = data.get("ffmpeg", "ffmpeg")
    accelerators = command([ff, "-hide_banner", "-hwaccels"]) if checks["ffmpeg"]["ok"] else {}
    encoders = command([ff, "-hide_banner", "-encoders"]) if checks["ffmpeg"]["ok"] else {}
    app_candidates = []
    for var in ("ProgramFiles", "ProgramFiles(x86)"):
        if os.environ.get(var):
            adobe = Path(os.environ[var]) / "Adobe"
            if adobe.is_dir():
                app_candidates += [str(x) for x in adobe.glob("Adobe Premiere Pro*")]
                app_candidates += [str(x) for x in adobe.glob("Adobe Media Encoder*")]
    sources = []
    for camera, p in roots:
        try:
            accessible = p.is_dir() and not is_link(p)
            if accessible:
                next(p.iterdir(), None)
        except OSError:
            accessible = False
        sources.append({"camera": camera, "path": str(p), "accessible": accessible})
    ancestor = next((p for p in (work, *work.parents) if p.exists()), None)
    space = shutil.disk_usage(ancestor).free if ancestor else None
    required_ok = all(checks[n]["ok"] for n in ("ffmpeg", "ffprobe")) and all(
        s["accessible"] for s in sources) and space is not None and space > 0
    report = {"schema_version": 1, "status": "pass" if required_ok else "blocked",
              "platform": platform.platform(), "cpu_count": os.cpu_count(),
              "python": sys.version, "checks": checks, "gpu_nvidia": gpu,
              "hardware_accelerators": accelerators, "encoders": encoders,
              "adobe_candidates_not_verified": app_candidates, "source_roots": sources,
              "free_bytes_on_work_volume": space,
              "note": "Preflight only; benchmark, encoder usability and MCP smoke test still required."}
    print(write_report(work, "doctor.json", report))
    return 0 if required_ok else 2


def probe(path, executable):
    result = command([executable, "-v", "error", "-show_format", "-show_streams",
                      "-of", "json", str(path)], timeout=90)
    if not result["ok"]:
        return {"status": "error", "error": result.get("error") or result["stderr"][-1500:]}
    try:
        metadata = json.loads(result["stdout"])
        return {"status": "ok", "ffprobe": metadata}
    except json.JSONDecodeError:
        return {"status": "error", "error": "Invalid ffprobe JSON"}


def inventory(data):
    work, roots = validate_config(data, require_sources=True)
    if not command([data.get("ffprobe", "ffprobe"), "-version"])["ok"]:
        raise ValueError("ffprobe unavailable")
    items, problems = [], []
    for camera, root in roots:
        def report_walk_error(err):
            problems.append({"camera": camera, "error": str(err)})
        for directory, dirs, files in os.walk(root, followlinks=False, onerror=report_walk_error):
            base = Path(directory)
            # Skip linked directories and files; do not traverse reparse points.
            dirs[:] = sorted(d for d in dirs if not is_link(base / d))
            for name in sorted(files):
                p = base / name
                try:
                    if is_link(p) or not p.is_file():
                        continue
                    ext = p.suffix.lower()
                    if ext not in VIDEO | PHOTO:
                        continue
                    stat = p.stat()
                    rel = p.relative_to(root).as_posix()
                    source_id = hashlib.sha256(f"{camera}\0{rel}".encode()).hexdigest()[:24]
                    fingerprint = hashlib.sha256(
                        f"{source_id}\0{stat.st_size}\0{stat.st_mtime_ns}".encode()).hexdigest()
                    item = {"source_id": source_id, "camera": camera, "relative_path": rel,
                            "absolute_path": str(p), "kind": "video" if ext in VIDEO else "photo",
                            "size": stat.st_size, "mtime_ns": stat.st_mtime_ns,
                            "fingerprint": fingerprint}
                    if item["kind"] == "video":
                        item.update(probe(p, data.get("ffprobe", "ffprobe")))
                    else:
                        item["status"] = "unprobed_photo"
                    items.append(item)
                except OSError as err:
                    problems.append({"camera": camera, "error": str(err)})
    errors = sum(i["status"] == "error" for i in items) + len(problems)
    per_camera = {cam: sum(i["kind"] == "video" and i["status"] == "ok" and i["camera"] == cam for i in items)
                  for cam, _ in roots}
    ok = errors == 0 and all(per_camera.values())
    output = {"schema_version": 1, "status": "pass" if ok else "blocked", "sources": items,
              "video_counts": per_camera, "errors": errors, "walk_problems": problems,
              "note": "Metadata only, not proof of full decode, CFR, quality or sync."}
    print(write_report(work, "inventory.json", output))
    print(f"{len(items)} media files, {errors} errors; status={output['status']}")
    return 0 if ok else 2


def ratio(value):
    if not isinstance(value, str):
        raise ValueError("FPS and speed must be rational strings")
    result = Fraction(value)
    if result <= 0:
        raise ValueError("FPS and speed must be positive")
    return result


def validate_edl(edl, source_manifest):
    """Conservative initial contract; requires separately verified CFR and frame count."""
    errors = []
    if edl.get("schema_version") != 1 or source_manifest.get("schema_version") != 1:
        return ["Expected schema_version=1"]
    lookup = {s["source_id"]: s for s in source_manifest["sources"]}
    try:
        fps = ratio(edl["fps"])
    except (KeyError, ValueError, ZeroDivisionError) as err:
        return [f"Invalid EDL fps: {err}"]
    shots = edl.get("shots", [])
    if not isinstance(shots, list) or not shots:
        return ["Empty/invalid shots"]
    prev = 0
    for i, shot in enumerate(shots):
        try:
            source = lookup[shot["source_id"]]
            if source.get("kind") != "video" or source.get("status") != "ok":
                raise ValueError("Source must be probed video")
            verified = source.get("verified_timing", {})
            if verified.get("cfr") is not True or type(verified.get("frames")) is not int:
                raise ValueError("CFR and frame count must be verified in a separate timing pass")
            source_fps = ratio(shot["source_fps"])
            if source_fps != ratio(verified["fps"]):
                raise ValueError("Source FPS mismatch")
            si, so, ri, ro = (shot[n] for n in ("source_in", "source_out", "record_in", "record_out"))
            if any(type(x) is not int for x in (si, so, ri, ro)):
                raise ValueError("Frame indexes must be integers")
            if not 0 <= si < so <= verified["frames"] or ri != prev or ro <= ri:
                raise ValueError("Source bounds or record gap/overlap error")
            speed = ratio(shot["speed"])
            expected_frames = Fraction(ro - ri) * source_fps * speed / fps
            if abs(expected_frames - (so - si)) > 1:
                raise ValueError("Source/record duration disagrees with FPS and speed")
            scale = shot.get("scale", 1.0)
            if type(scale) not in (int, float) or not 1 <= scale <= 1.2:
                raise ValueError("Scale outside starter contract (1.0–1.2)")
            if not isinstance(shot.get("reason"), str) or not shot["reason"].strip():
                raise ValueError("Editorial reason missing")
            prev = ro
        except (KeyError, TypeError, ValueError, ZeroDivisionError) as err:
            errors.append(f"shot {i}: {err}")
    return errors


def validate_repo():
    root = Path(__file__).resolve().parents[1]
    skills = set()
    for path in (root / ".agents/skills").glob("*/SKILL.md"):
        lines = path.read_text(encoding="utf-8").splitlines()
        if len(lines) < 5 or lines[0] != "---" or lines[3] != "---" or lines[1] != f"name: {path.parent.name}" or not lines[2].startswith('description: "'):
            raise ValueError(f"Invalid skill frontmatter: {path}")
        skills.add(path.parent.name)
    if skills != SKILLS:
        raise ValueError(f"Skill set mismatch: {skills ^ SKILLS}")
    for path in ("AGENTS.md", "docs/HANDOFF.md", "docs/INTEGRATIONS.md", "docs/AUDIT.md", "docs/ARCHITECTURE.md"):
        if not (root / path).is_file():
            raise ValueError(f"Missing {path}")
    read_json(root / "config/project.example.json")
    print(f"Repository structure OK; {len(skills)} skill manifests")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for cmd in ("doctor", "inventory", "validate-timeline"):
        p = sub.add_parser(cmd)
        p.add_argument("--config", required=True)
        if cmd == "validate-timeline":
            p.add_argument("--timeline", required=True)
            p.add_argument("--manifest", help="Defaults to work_root/inventory.json")
    sub.add_parser("validate-repo")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "validate-repo":
            return validate_repo()
        data = read_json(args.config)
        if args.cmd == "doctor":
            return doctor(data)
        if args.cmd == "inventory":
            return inventory(data)
        work, _ = validate_config(data)
        errors = validate_edl(read_json(args.timeline), read_json(args.manifest or work / "inventory.json"))
        print(json.dumps({"status": "fail" if errors else "pass", "errors": errors}, ensure_ascii=False, indent=2))
        return 2 if errors else 0
    except (ValueError, OSError, KeyError, TypeError) as err:
        print(f"BLOCKED: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
