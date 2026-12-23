# Validação do bootstrap
Executada em Python 3.12 no ambiente de preparação:
- `python -m unittest discover -s tests -v`: 8 testes aprovados (roots, sobreposição, missing source, escrita atômica, EDL slow-motion, bounds/gap/speed/scale, timing não verificado, estrutura).
- `python scripts/editctl.py validate-repo`: 7 manifestos de skill e documentos verificados.
- O validador de EDL v1 foi exercitado em dados sintéticos. Exige `verified_timing` CFR/fps/frames aferidos; implementar etapa timing e contratos avançados na próxima fase. Não marque vídeos como verificados apenas pelos metadados.
- Smoke test gerou 2 clipes sintéticos via FFmpeg (cartões fictícios CAM_A e CAM_B), executou doctor e inventory com exit code 0, 2 mídias e 0 erros. Não versionar relatórios.
- Instalação Windows do operador, biblioteca de mídias completa, GPU, Premiere/CEP, geração musical, visão ROI, sync, montagem e render final não testados; gates em docs/HANDOFF.md. Não interpretar testes preliminares como edição cinematográfica concluída.
## Reproduzir
No clone local: rode os comandos do README. Execute novamente após cada mudança. Use projeto descartável para testes de edição. Nenhum workflow remoto processará a filmagem.
