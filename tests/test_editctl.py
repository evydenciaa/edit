import copy
import json
import tempfile
import unittest
from pathlib import Path
from scripts.editctl import overlap, validate_config, validate_edl, write_report, validate_repo


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.config = {"schema_version": 1, "source_roots": [
            {"camera": "A", "path": str(self.root / "a")},
            {"camera": "B", "path": str(self.root / "b")}],
            "work_root": str(self.root / "work")}
        for key in ("a", "b"):
            (self.root / key).mkdir()
        self.manifest = {"schema_version": 1, "sources": [
            {"source_id": "src", "kind": "video", "status": "ok",
             "verified_timing": {"cfr": True, "fps": "60000/1001", "frames": 120}}]}
        self.edl = {"schema_version": 1, "fps": "24000/1001", "shots": [
            {"source_id": "src", "source_in": 0, "source_out": 60,
             "source_fps": "60000/1001", "record_in": 0, "record_out": 60,
             "speed": "2/5", "scale": 1.1, "reason": "synthetic B-roll"}]}

    def tearDown(self):
        self.temp.cleanup()

    def test_root_validation(self):
        work, sources = validate_config(self.config, require_sources=True)
        self.assertEqual(work, self.root / "work")
        self.assertEqual(len(sources), 2)
        self.assertTrue(overlap(self.root / "a", self.root / "a" / "cache"))
        self.assertFalse(overlap(self.root / "a", self.root / "b"))

    def test_reject_source_output_overlap(self):
        self.config["work_root"] = str(self.root / "a" / "cache")
        with self.assertRaises(ValueError):
            validate_config(self.config)

    def test_missing_source(self):
        self.config["source_roots"][1]["path"] = str(self.root / "missing")
        with self.assertRaises(ValueError):
            validate_config(self.config, require_sources=True)

    def test_write_atomic(self):
        path = write_report(self.root / "work", "test.json", {"v": 1})
        self.assertEqual(json.loads(path.read_text()), {"v": 1})
        write_report(self.root / "work", "test.json", {"v": 2})
        self.assertEqual(json.loads(path.read_text()), {"v": 2})
        with self.assertRaises(ValueError):
            write_report(self.root / "work", "../test.json", {})

    def test_edl_valid_slow_motion(self):
        self.assertEqual(validate_edl(self.edl, self.manifest), [])

    def test_edl_bounds_gap_and_speed(self):
        for field, value in (("source_out", 121), ("record_in", 2),
                             ("speed", "1/1"), ("scale", 1.5)):
            candidate = copy.deepcopy(self.edl)
            candidate["shots"][0][field] = value
            self.assertTrue(validate_edl(candidate, self.manifest), field)

    def test_edl_no_unverified_timing(self):
        self.manifest["sources"][0].pop("verified_timing")
        self.assertTrue(validate_edl(self.edl, self.manifest))

    def test_repo(self):
        self.assertEqual(validate_repo(), 0)


if __name__ == "__main__":
    unittest.main()
