---
name: edit-premiere-render
description: "Operar Premiere Pro com MCP/CEP verificado, montar a timeline e exportar profissionalmente; fallback FFmpeg headless quando o bridge não funciona. Use para edição, MCP, effects, proxies, export, render."
---

# edit-premiere-render

1. Leia docs/INTEGRATIONS.md. Inspecionar versão Premiere/AME, Node, Codex e licença. Auditar upstream, fixar revisão, instalar somente ponte confiável local; não desativar assinatura, não modificar outros clientes. Skill upstream e plugin Codex conforme README; verificar get_capabilities, verify_premiere_connection quando existentes. Não supor ferramentas.
2. Smoke test em projeto descartável: import, cut, crop e velocidade, áudio, efeito, salvar projeto novo, exportar 10s e ler resultados. Success pode não significar que efeito ocorreu: confira propriedades e render. Se falhar, limitar diagnóstico e usar FFmpeg, sem bloquear a edição por plugin.
3. EDL é fonte de verdade independente. Validar antes de montar e reler estado por lote; IDs/frames e timebase corretos, effects/cor/keyframes explicitamente mapeados. Não mexer em projeto ativo existente. XML FCP7/OTIO só se adaptador/import roundtrip passar; não prometer equivalente de efeitos.
4. Fallback: renderiza segmentos a formato consistente com trims frame-exatos, crop, cor, títulos e áudio; combinar/mixar com PTS consistente, evitando várias recompressões. Benchmark hardware encoders comparado a software. Render piloto 30–60s e prévia 720p completa antes do master. Entregar .prproj apenas se efetivamente criado e reaberto.
5. Master 1080p SDR Rec.709 DNxHR/ProRes se suportado, MP4 H264/AAC 48kHz faststart, projeto/EDL editável e logs privados. Validar decode integral e metadados. Nunca sobrescrever export final sem autorização.
