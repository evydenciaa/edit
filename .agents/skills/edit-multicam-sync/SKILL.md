---
name: edit-multicam-sync
description: "Sincronizar gravações discontinuas de dois cartões por áudio, offset e deriva; criar grupos multicâmera confiáveis e preservar momentos sem cobertura simultânea."
---

# edit-multicam-sync

1. Não usar timestamp absoluto ou número de arquivo como sincronismo (relógios divergentes na auditoria). Extrair audio mono para fingerprints, guardar áudio estéreo original separado; lidar com trilhas quase silenciosas.
2. Testar Align ou correlação robusta FFT/GCC-PHAT em amostra real; comparar áudio distintivo e coerência visual, estimar offset e drift, confirmar dois pontos quando possível. Repetições musicais podem gerar match falso. Não casar tudo compulsoriamente.
3. Gerar sync.json com source_id, spans, offset, residual em frames, precisão, confidence, método e evidência; lista unmatched. Se áudio quase mudo ou match fraco, manter independente e usar cronologia relativa apenas como hipótese. Evitar deriva e eco; escolher melhor áudio para trecho, crossfade natural.
4. Criar multicam/track groups no Premiere se comprovado e backend suporta; caso contrário EDL com alternância de câmera validada. Gate: pares confirmados, fora de sobreposição explícito, sem falso sync. Não alegar sucesso sem render de teste.
