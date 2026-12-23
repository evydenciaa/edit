---
name: edit-cinematic-story
description: "Dirigir montagem cinematográfica verdadeira de eventos, storyboard, seleção de tomadas, sequência, cor, slow motion, títulos e EDL com continuidade e equilíbrio narrativo."
---

# edit-cinematic-story

1. Use inventory, segments, sync, transcript e reframe. Organize momentos reais: abertura de detalhes, encontros, emoção, festa, clímax e fechamento quando registrados. Proteger falas completas e acontecimentos únicos; equilibrar homenageados conforme material, sem inventar fatos. Confirme grafia/títulos com briefing privado, não publicar dados.
2. Decida planos geral/médio/close e cortes orgânicos, J/L cuts, reações reais, continuidade e ritmo. Plano típico 2–5s mas mantenha falas relevantes. Evitar repetição e efeitos chamativos. Cor por plano, SDR Rec.709, investigar range/transferência; não replicar LUT em todos, preservar pele e highlights possíveis.
3. Piloto 23,976 vs 29,97 fps; 59,94 -> slow 40% ou 50% quando adequado, sem diálogo lento. Fonte 1080p: não anunciar 4K genuíno. Títulos discretos e identidade de convite real; sem alterar rosto ou fabricar cenas.
4. EDL timeline JSON frame-exata conforme docs/ARCHITECTURE.md; half-open, racional fps/speed, source_id, reason e record times. Estender schema audio/cor/crop/títulos com testes antes do uso. Execute validate-timeline; não aceitar mídia offline ou bounds incertos; ampliar análise CFR/VFR quando necessário. Reler render do piloto e ajustar.
5. Entregar storyboard privado, EDL, lista momentos faltantes e decisões justificadas.
