# Evydência Edit — AI-first filmmaking

Base de trabalho local para Codex editar eventos multicâmera profissionalmente, com Premiere Pro como backend preferencial **se validado**, e FFmpeg como fallback. O repositório é público: contém exclusivamente código, templates e documentação técnica, nunca mídias ou informações pessoais de clientes.

## Comece aqui (Windows)

1. Clone/abra o repositório em uma sessão local do Codex com acesso à unidade local de mídia.
2. Leia [AGENTS.md](AGENTS.md) e [docs/HANDOFF.md](docs/HANDOFF.md). Escolha o modelo mais capaz disponível (Astra se disponível); a automação não depende de um nome de modelo específico.
3. Copie o template para configuração privada e ajuste caminhos; use SSD fora das pastas originais.
   ```powershell
   Copy-Item config/project.example.json project.local.json
   notepad project.local.json
   python scripts/editctl.py doctor --config project.local.json
   python -m unittest discover -s tests -v
   python scripts/editctl.py inventory --config project.local.json
   ```
4. Leia os relatórios no `work_root` configurado. Não prossiga se fontes inacessíveis ou se não houver backend de edição/exportação funcional. O agente deve implementar as fases restantes conforme os contratos e executar um piloto de 30–60 s antes da montagem completa.

## Estado desta entrega

- Implementados: configuração de exemplo, preflight, inventário FFprobe, validação de estrutura do repo e timeline básica, testes unitários; instruções e skills.
- Especificados para próxima fase: análise de foco ROI, classificação visual, áudio/sync, crop, trilha AI, timeline Premiere/FFmpeg, piloto e QA. **Não estão implementados nem validados no Windows ainda.**
- [Arquitetura e entregáveis](docs/ARCHITECTURE.md) · [Auditoria técnica](docs/AUDIT.md) · [Integrações pesquisadas](docs/INTEGRATIONS.md) · [Handoff](docs/HANDOFF.md)
- Skills em `.agents/skills/<nome>/SKILL.md`. Cada uma pode ser carregada sob demanda.

Não instale dependências desconhecidas nem envie imagens, áudio, proxies ou logs privados para serviços externos. Não publique exportações sem autorização. Confira o diff antes de qualquer commit.
