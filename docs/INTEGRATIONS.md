# Integrações revisadas — confirmar versões antes de instalar
| Ferramenta | Papel | Limitação/gate |
|---|---|---|
| [Premiere MCP](https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP) | Operações Premiere por Codex | Leia README, QUICKSTART, SECURITY, KNOWN_ISSUES, issue #100, package.json; CEP produção documentada, compatibilidade Windows/assinatura variável. |
| [Adobe UXP](https://developer.adobe.com/premiere/uxp/) | API oficial | Não confundir API oficial com bridge UXP experimental/histórico de falha do MCP da comunidade. |
| [Adobe Media Intelligence](https://helpx.adobe.com/br/premiere/desktop/organize-media/file-organization/search-for-media-using-ai-powered-media-intelligence.html) | Busca visual/diálogo | Não presumir acesso programático ao índice via MCP. |
| [FFmpeg](https://ffmpeg.org/) | Decode, proxy, export, áudio e QA | Testar aceleração GPU versus CPU na máquina, filtros e codecs presentes. |
| [Align](https://github.com/FedyaLight/align) | Match de áudio | Testar gravação descontínua e pares sem sobreposição, não forçar correspondência. |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Transcrição local pt | Testar modelo e GPU, confiança e tempos. |
| [OpenCV](https://github.com/opencv/opencv) | Métricas e tracking | Calibrar ROI por escala; fundo/ruído adulteram métrica global. |
| [MediaPipe](https://github.com/google-ai-edge/mediapipe) | Detector/landmarks | Não identificar pessoas biometricamente; AutoFlip legado descontinuado, não usar como fundação. |
| [DOVER](https://github.com/VQAssessment/DOVER) | Qualidade técnica/estética | Mobile opcional; validar licença/custo e não decidir sozinho. |
| [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5) / [ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | Score instrumental local | Escolher via benchmark, memória VRAM e licença de pesos/saída. |
| [librosa](https://github.com/librosa/librosa) | Beat/onset/tempo | Rubato/ambiguidade: não quantizar todas as cenas. |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Intercâmbio | Verificar adaptadores/roundtrip; não prometer import nativo no Premiere. |
| [pyCapCut](https://github.com/GuanYixuan/pyCapCut) | Alternativa teaser | Draft dependente da versão; eventual export manual. Não é base. |

## Premiere MCP: procedimento de integração seguro
- Verificar Premiere/AME/Node/Codex e documentação upstream exata. Repositório anuncia mais de 280 ferramentas; pode variar. Leia a skill upstream (skills/premiere-pro-mcp/SKILL.md) e configure somente uma ponte verificada. Fixe revisões e dependências; não execute "latest" indiscriminadamente.
- README documenta, do clone revisado, `codex plugin marketplace add .` e `codex plugin add premiere-pro-mcp@adobe-premiere-pro-mcp`. Em Windows há procedimento manual ou setup:win; revisar alterações a outros clientes e registro antes de qualquer execução; evitar privilégios elevados/assinatura desabilitada. Use extensão confiável e assinada quando necessária.
- Configure pasta privada de bridge idêntica no servidor e no painel (local). Reinicie somente os componentes necessários. Descubra ferramentas, get_capabilities e verify_premiere_connection se disponíveis, leia projeto ativo; teste scratch project sem tocar em projetos de cliente.
- Gate: import real, trim, posições, crop/scale, áudio, velocidade, efeitos, salvar novo projeto, render 10s; confirmar timeline e render por leitura posterior. Não confiar em success sem observação. Se não passar, usar backend FFmpeg. Não depender do MCP como única via.
