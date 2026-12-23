---
name: edit-preflight-ingest
description: "Diagnosticar hardware e Premiere/Codex no Windows, inventariar cartões multicâmera, planejar proxies e cache local. Use quando iniciar edição, verificar origens locais, metadados, FFmpeg, GPU ou retomar ingestão."
---

# edit-preflight-ingest

1. Leia AGENTS.md e docs/ARCHITECTURE.md. Crie project.local.json pelo template, sem publicar. Verifique fontes e work root separado; não siga links/junctions não auditados.
2. Execute doctor e inventory com scripts/editctl.py. Confira versão de FFmpeg/ffprobe, GPU/VRAM/SSD, acesso origens locais, erros por mídia, FPS racional/timebase, áudio, range e timestamps. Se faltar fonte, pare.
3. Benchmark CPU/GPU em 30–60s. Não duplicar todos os originais da rede nem criar proxies antes de medir; uma passagem de decode e amostragem leve. Cache chaves de fingerprint+versão+config e retomável; nunca sobrescrever originais. Use caminhos Unicode.
4. Entregue manifesto, erros e plano de backend em work_root. Consulte as lições gerais em docs/AUDIT.md; não assumir características de todos os arquivos. Gate: fontes acessíveis, inventário consistente, capacidade de processar e espaço estimado. Se arquivo falhar, marque exceção, não exclua.
