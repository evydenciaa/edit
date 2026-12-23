---
name: edit-qa-handoff
description: "Auditar piloto, timeline e exportações de filme, qualidade técnica/editorial, problemas de foco/crop/cor, áudio e integridade. Use para avaliação final, refinamento, teste regressivo e handoff."
---

# edit-qa-handoff

1. Execute testes de código e validador EDL. Confirme fontes intactas, caminhos e relink, intervalos válidos, sobreposição/gaps intencionais, FPS racional e velocidade. Sem fonte real não declarar end-to-end.
2. Piloto 30–60s de duas câmeras/planos distintos e fala quando disponível. Veja quadros nos cortes, crop, pele, foco e highlights; escute som/música se capacidade disponível. Compare com originais; QA automatizado não comprova emoção. Corrija e re-renderize. Autônomo só prosseguir se gates críticos passarem; anotar subjetividades.
3. Prévia completa: inspeção de cortes/início/fim, cena preta/congelada não intencional, mídia offline, clipping, silêncio, sync/eco, loudness true peak, all titles grafia e safe area, narrativa e dois protagonistas. Preservar falas e momentos únicos. Usar decode FFmpeg integral e ffprobe. Inspecionar render final, não somente timeline.
4. QA report privado com pass/fail/blocked por item, evidência, testes e limitações; verificar arquivos abrem, backup/relink. Entregar master, MP4 e timeline/EDL apenas se produzidos. Não publicar mídia ou relatórios privados em GitHub; não alegar perfeição. Revisão humana opcional/recomendada para escolha artística.
