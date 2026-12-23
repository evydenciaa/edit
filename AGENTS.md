# AGENTS.md — Evydência Edit

## Objetivo
Entregar filme de evento real, em qualidade profissional, por fluxo AI-first retomável. Codex dirige e opera; scripts processam em lote; Premiere Pro monta/acaba quando suas operações passarem em smoke test. FFmpeg deve permitir export independente. Não adquira outro editor nem construa UI sem necessidade.

## Primeira sessão
1. Leia docs/HANDOFF.md, docs/AUDIT.md e docs/ARCHITECTURE.md. Reconheça o estado real via git status e testes; não confunda especificação com implementação.
2. Crie/ajuste project.local.json a partir de config/project.example.json (não versionar). Execute doctor e inventory (scripts/editctl.py). Verifique CPU, GPU, VRAM, decoder/encoder, SSD, acesso origens locais, Premiere/AME, Codex e dependências.
3. Prossiga na ordem das skills abaixo. Faça checkpoints e aceite o piloto antes do render definitivo; em modo autônomo, avance somente com gates objetivos aprovados e registre decisões estéticas não confirmadas.

## Regras não negociáveis
- Fontes somente leitura; nem renomeie, mova, sobrescreva ou apague originais. Work root separado, preferencialmente SSD; rejeite sobreposição de caminhos e links/junctions não auditados.
- Repo público: proíba mídias de clientes, nomes, datas pessoais, metadados, transcrições, nomes de arquivos privados, tokens, logs e chaves em commits, inclusive issues/PRs. Inspecione diff e índices. Preserve fotos/vídeos de menores e privacidade; processamento local por padrão. Pedir autorização antes de enviar quadros/áudio ao modelo remoto/terceiros.
- Instalação: revisar código/licenças, fixar versões/commits, não desabilitar segurança de CEP/Windows, não mudar configs de outros apps, não usar API paga/conta sem autorização. Não invente ferramentas MCP; descubra capacidades efetivas.
- Fonte de verdade: manifest de mídias e EDL JSON versionado localmente; toda referência a source_id, intervalo de frames, FPS racional e transform precisa ser verificável. Validar após cada lote. Nunca publicar, reaproveitar material de outro cliente ou sobrescrever exportação.
- Proteger momentos únicos e narrativa real: sem gerar pessoas, cenas ou voz falsa; não inferir identidade biométrica. Clipes desfocados só entram por necessidade editorial sinalizada. Não escolher por métrica global, cronologia de relógio incorreto ou número do arquivo.
- Som original dos momentos importantes + trilha instrumental ORIGINAL gerada por IA. Verificar licenças dos pesos e termos de saída. Sem imitar obra/artista; sem inventar depoimentos.
- Não fingir que viu/ouviu/validou algo não inspecionado. Reportar progresso, erros, gates e limitações. Se acesso físico não existe, interromper fases dependentes.

## Skills do repo (carregar apenas as relevantes)
- `edit-preflight-ingest`: diagnóstico do Windows, inventário e proxies/cache.
- `edit-vision-culling`: análise técnica e multimodal, melhor take, ROI e crop.
- `edit-multicam-sync`: sincronização robusta de duas câmeras por áudio.
- `edit-cinematic-story`: montagem narrativa, tempos, cor, títulos, velocidade.
- `edit-ai-score`: trilha original, cue sheet e mix.
- `edit-premiere-render`: Premiere MCP seguro, EDL/FFmpeg fallback e exportação.
- `edit-qa-handoff`: piloto, validação, revisão e entrega.
Ver cada SKILL.md em .agents/skills/.

## Comandos e qualidade
- `python -m unittest discover -s tests -v` e `python scripts/editctl.py validate-repo`.
- `python scripts/editctl.py doctor --config project.local.json`
- `python scripts/editctl.py inventory --config project.local.json`
- `python scripts/editctl.py validate-timeline --config project.local.json --timeline <arquivo>`
- Antes de alterações: teste sintético pequeno, depois amostra real local (não versionar). Use timeout, subprocess sem shell, escrita atômica dos relatórios, cache por fingerprint e arquivos temporários no work_root. Prefira uma passagem de decode, filas limitadas por memória/IO, processamento por segmentos.
- Mantenha documentação e testes em sincronia; atualize docs/HANDOFF.md com status verdadeiro (sem dados privados); não faça commit de resultados de cliente.
