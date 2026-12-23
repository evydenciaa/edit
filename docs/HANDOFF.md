# Handoff — primeira execução no Codex local

Estado: bootstrap preparado; processamento real e plugins ainda não testados no computador do operador. Não use esta documentação como prova de que o Premiere está instalado ou MCP está conectado.

**Prompt inicial sugerido**: "Leia AGENTS.md, docs/HANDOFF.md e as skills aplicáveis. Execute o preflight e inventário local dos dois cartões conforme project.local.json; valide hardware, compatibilidade, versões/licenças e acesso às fontes sem modificá-las. Implemente e teste o pipeline retomável por estágios, priorizando análise de foco na pessoa/objeto, seleção narrativa, sincronização de áudio, crop discreto e música instrumental original via IA. Faça primeiro piloto de 30 a 60 segundos, QA e refinamento. Se o Premiere MCP falhar, use FFmpeg e timeline independente. Depois execute o filme completo quando os gates passarem. Não publique mídia nem dados privados. Registre resultados e limitações."

## Ordem operacional
1. Copiar config e testar scripts com testes unitários. Executar doctor e inventory reais. Confirmar diretórios de saída; se origens locais não existe na sessão, executar no Windows local e não simular.
2. Benchmark 30–60 s CPU/GPU, medir decode, IO e VRAM, decidir proxies. Criar cache versionado e tarefas retomáveis.
3. Implementar/testar análise visual e áudio em poucos clipes representativos antes de percorrer a base; triagem 2fps, ROI original e eventos temporalmente densos só quando necessário.
4. Implementar sync multiclipes descontínuos, storyboard e EDL frame-exata. Não assumir sobreposição; registrar unmatched.
5. Testar conexão Premiere em projeto descartável e smoke test de todos os recursos necessários (crop, speed, áudio, efeito e export). Falhou? Usar FFmpeg, XML opcional validado, sem insistência repetida.
6. Gerar música original, montar piloto, avaliar QA, corrigir. Autônomo: continuar apenas sem falha crítica; documentar decisões subjetivas. Se referência de identidade indispensável ou trilha externa necessária, pedir autorização.
7. Montar filme completo, render preview, analisar cortes/áudio/cor, revisar, exportar filme/master/timeline local. Gate final: ffmpeg decode integral, duração, mídia relink, sem gaps inesperados, áudio e cor. Não confundir validação técnica com aprovação artística.

## Estado a atualizar localmente
Use work_root/state.json ou relatório local privado para status, duração, evidências e tarefas. Estágios: pending/running/pass/fail/blocked. Erros não são sucesso. Este repo público não recebe logs, nomes ou material.
