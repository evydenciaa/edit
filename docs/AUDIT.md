# Recomendações da auditoria — política pública e genérica

O diagnóstico real de cada evento é executado no computador local. Não disponibilize valores medidos, nomes de arquivos, nomes de pessoas, datas, endereços, caminhos reais, metadados ou resultados de filmagens no GitHub.

## Checklist de inspeção
- Inventariar formatos, codecs, resolução, bit depth, fps/timebase, canais/taxa de áudio, data/relógio e tags de nível/cor e transferência.
- Testar decodificação integral de uma amostra, e do render final. FFprobe comprova metadados, não qualidade, CFR ou integridade visual.
- Relógios de câmera podem divergir: data absoluta não define sincronismo. Compare fingerprints/correlação de áudio e evidência visual/temporal.
- Full/limited range e diferentes tags de transferência exigem interpretação correta com scopes; não presumir Log, LUT comum ou possibilidade de recuperar highlights totalmente estourados.
- A 2 fps/640x360, a variância de Laplaciano global e luminância são métricas de triagem. Fundo nítido pode mascarar pessoa desfocada, e bokeh intencional ou superfícies lisas reduzem escores. Medir ROI do assunto/olhos/objeto original e sequência. Não usar limiares universais.
- Áudio muito baixo e pico digital próximo ao limite são sinais de atenção. Não declarar clipping audível sem confirmação. Medir picos, loudness, ruído, silêncio e coerência visual.
- Escolher duração/velocidade/crop com base nos formatos efetivamente encontrados; calibrar em amostras representativas.
- Registrar todas as medições apenas no workspace privado; revisar um piloto antes do filme inteiro.
