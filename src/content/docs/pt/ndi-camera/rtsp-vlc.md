---
title: RTSP e VLC
description: Assista ou grave seu iPhone com o VLC, o ffplay ou um encoder de hardware usando o link RTSP.
---

O RTSP é um link de vídeo padrão, compreendido por muitos players, encoders e gravadores. O Stream Studio NDI Camera o oferece além do NDI® e do link de navegador, **sem nada para instalar**.

## Seu link RTSP

```
rtsp://IP:8554/preview
```

`IP` é o endereço do seu iPhone, por exemplo `rtsp://192.168.1.42:8554/preview`. Quando a transmissão está ativa e nenhum receptor está conectado ainda, o cartão **Conecte seu software** mostra o link completo (se você escolheu "VLC ou outro player RTSP" ao abrir o app pela primeira vez, ele aparece em letras grandes e você pode selecioná-lo para copiar).

:::note
O link RTSP funciona **apenas durante a transmissão**. Toque em **Ao vivo** primeiro.
:::

## Abrir no VLC

1. No iPhone, toque em **Ao vivo**.
2. No VLC, escolha **Mídia → Abrir fluxo de rede** (no Mac: **File → Open Network**).
3. Cole o link RTSP e clique em **Reproduzir**.

:::note[Captura de tela]
<!-- SCREENSHOT: VLC "Open Network Stream" dialog with rtsp://IP:8554/preview -->
Captura de tela em breve.
:::

## Abrir com o ffplay

Se você tem o FFmpeg instalado:

```sh
ffplay rtsp://192.168.1.42:8554/preview
```

Para um atraso menor, você pode reduzir o buffer:

```sh
ffplay -fflags nobuffer -flags low_delay rtsp://192.168.1.42:8554/preview
```

## Encoders, gravadores e outros softwares

A maioria dos encoders de hardware, gravadores, videowalls e softwares de NVR/segurança aceita uma URL RTSP como fonte. Cole o mesmo link na entrada "RTSP", "câmera IP" ou "fluxo de rede" deles.

## Dicas

- O RTSP usa pouca banda (vídeo H.264 comprimido, alguns Mbit/s), então funciona bem em um Wi-Fi comum.
- Os players fazem buffer do RTSP, então o atraso é maior do que com o NDI ou o link de navegador. Use NDI ou o navegador se precisar de baixa latência.
- Se o player mostrar um erro logo depois que você inicia a transmissão, espere alguns segundos e tente de novo. Veja [O RTSP não inicia](/pt/ndi-camera/troubleshooting/#rtsp-erro-503-ou-início-lento).
- A resolução segue a configuração do app (720p por padrão). Veja [Configurações da câmera](/pt/ndi-camera/camera-settings/#resolução).
