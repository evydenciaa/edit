---
name: edit-ai-score
description: "Criar trilha musical instrumental original por IA local, cues cinematográficos, beat grid, sincronização ao filme, mixagem e loudness. Use em geração musical, sound design e tratamento de falas."
---

# edit-ai-score

1. Use storyboard/cue timings: tema original recorrente, abertura piano e cordas, chegada alegre, afeto, celebração, reprise. BPM referências 65–80, 90–105, 60–80, 105–120, 65–80. Não copiar música/artista, nem criar voz de convidado.
2. Revisar ACE-Step 1.5/Flash (docs/INTEGRATIONS.md), licença do software/pesos/saída, GPU/VRAM, API/CLI real; benchmark Turbo/Flash e XL se couber. Fixar versão; gerar 3–5 variações com seed/prompt e WAV. Se local impossível, pedir aprovação de serviço externo sem filmagens. Não presumir disponibilidade de stems.
3. Ouvir/avaliar com capacidade real (ou indicar ausência de escuta); selecionar motivos coerentes, sem ruído/vozes/artefatos, repetir leitmotiv próprio. Medir beat/onsets/BPM com librosa, alinhar frases e cortes importantes, respeitar rubato/diálogo. Não forçar todos os cortes em batidas.
4. Documentar music_cues.json + music_manifest (model, license, seed, prompt, durations, paths, tempo); separar música, diálogo e ambiente, ducking sob fala, crossfade e mix estéreo 48kHz, limiter. Referência web −14 LUFS integrado e ≤−1 dBTP; medir em export. Não declarar titularidade legal/exclusividade sem evidência.
5. Gate: trilha original licenciada para uso pretendido, áudio natural, falas claras, sem clipping/voz sintética falsa, render verificado.
