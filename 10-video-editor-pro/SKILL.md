---
name: 10-video-editor-pro
description: "Edite vídeos, Reels, Shorts e animações com FFmpeg, Remotion ou MoviePy; use ao receber mídia, roteiro ou pedido de vídeo final."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Edição audiovisual local

## Procedimento

1. Inspecione arquivos com ffprobe: duração, FPS, resolução, canais, codecs e orientação; preserve os originais.
2. Defina formato, duração, ritmo, roteiro, cortes e entregável. Para Reels, proponha 1080×1920, sem esticar a imagem; use crop ou padding conforme o assunto.
3. Monte uma timeline com tempos de entrada e saída, áudio, títulos e transições. Para cortes e conversão, prefira FFmpeg; para animação e gráficos, Remotion. Use Whisper local se disponível e revise legendas.
4. Renderize uma amostra curta quando mudanças complexas justificarem; revise quadros, sincronia, legibilidade e volume. Renderize o MP4 final com H.264, AAC e faststart se compatível.
5. Verifique a duração real, ausência de quadros pretos inesperados, áudio e dimensões; entregue vídeo e, quando possível, script/timeline reproduzível.

## Pré-requisitos e limites

- FFmpeg e ffprobe instalados; Node e Remotion apenas se necessário; Whisper local opcional.
- Não envie mídias para serviços externos sem autorização; use áudio licenciado; não invente cenas reais ou declare que houve render sem arquivo.
- Para geração de filmagens realistas inéditas, explique a necessidade de um modelo separado; não consuma créditos sem aprovação.

## Entrega e validação

MP4 9:16 abre, duração solicitada respeitada dentro da tolerância combinada, voz audível, legendas sincronizadas e originais intactos.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
