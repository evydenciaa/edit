---
name: edit-vision-culling
description: "Selecionar takes por foco real, estabilidade, iluminação, conteúdo, qualidade estética e reenquadramento. Use para detectar desfoco, escolher clipes, corrigir crop/close-up, rastrear assunto e avaliar qualidade visual."
---

# edit-vision-culling

1. Leia docs/AUDIT.md e docs/ARCHITECTURE.md. Implementar triagem FFmpeg/OpenCV 2fps a 640×360, luminância/picos, variação de nitidez, movimento, áudio. Calibrar em amostras diversas; métricas globais são sinais, não veredito.
2. Para candidatos, use detecção de rosto/pessoa/objeto e ROI real em resolução original; medir Laplacian/Tenengrad normalizado pela escala, sequência temporal, focus hunting, obstruções, olhos/cabeça, composição, exposição e estabilidade. Bokeh de fundo não é defeito. DOVER-Mobile opcional após licença e benchmark. Não atribuir identidade por face; sem dados biométricos; se necessário peça referência autorizada/manual.
3. Compare ângulos sincronizados disponíveis. Escore inicial relevância 35, foco do assunto 25, enquadramento 15, estabilidade 10, cor/exposição 10 e áudio 5; adaptar para fala/B-roll e preservar momentos únicos mesmo tecnicamente imperfeitos. Registrar motivos/intervalos/confiança em segments.json.
4. Crop só se melhorar história/enquadramento. Preferir close real; 100–115%, até 120% com justificativa e foco suficiente; não ampliar para recuperar blur. Manter cabeças, grupos, olhar e margens; tracking temporal suave, dead zone, sem pulsação. Registrar keyframes em reframe.json e comparar prévia original versus crop. Se avaliação incerta, mantenha plano ou sinalize.
5. Não enviar quadros a serviço remoto sem autorização. Relatar falsos positivos, limites, quantidade e evidências; não descartar mídia.
