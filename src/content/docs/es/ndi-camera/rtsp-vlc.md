---
title: RTSP y VLC
description: Mira o graba tu iPhone con VLC, ffplay o un codificador hardware usando el enlace RTSP.
---

RTSP es un enlace de vídeo estándar que entienden muchos reproductores, codificadores y grabadores. Stream Studio NDI Camera lo ofrece además de NDI® y el enlace de navegador, **sin nada que instalar**.

## Tu enlace RTSP

```
rtsp://IP:8554/preview
```

`IP` es la dirección de tu iPhone, por ejemplo `rtsp://192.168.1.42:8554/preview`. Cuando el directo está activo y aún no hay ningún receptor conectado, la tarjeta **Conecta tu software** muestra el enlace completo (si elegiste "VLC u otro reproductor RTSP" la primera vez que abriste la app, se muestra en letra grande y puedes seleccionarlo para copiarlo).

:::note
El enlace RTSP funciona **solo mientras el directo está activo**. Toca primero **En directo**.
:::

## Abrirlo en VLC

1. En el iPhone, toca **En directo**.
2. En VLC, elige **Medio → Abrir ubicación de red** (en Mac: **File → Open Network**).
3. Pega el enlace RTSP y haz clic en **Reproducir**.

:::note[Captura de pantalla]
<!-- SCREENSHOT: VLC "Open Network Stream" dialog with rtsp://IP:8554/preview -->
Captura de pantalla próximamente.
:::

## Abrirlo con ffplay

Si tienes FFmpeg instalado:

```sh
ffplay rtsp://192.168.1.42:8554/preview
```

Para reducir el retardo, puedes reducir el búfer:

```sh
ffplay -fflags nobuffer -flags low_delay rtsp://192.168.1.42:8554/preview
```

## Codificadores, grabadores y otros programas

La mayoría de codificadores hardware, grabadores, videowalls y software NVR/de videovigilancia aceptan una URL RTSP como fuente. Pega el mismo enlace en su entrada "RTSP", "cámara IP" o "flujo de red".

## Consejos

- RTSP usa poco ancho de banda (vídeo H.264 comprimido, unos pocos Mbit/s), así que funciona bien en una Wi-Fi normal.
- Los reproductores almacenan RTSP en búfer, así que el retardo es mayor que con NDI o el enlace de navegador. Usa NDI o el navegador si necesitas baja latencia.
- Si el reproductor muestra un error justo después de iniciar el directo, espera unos segundos y vuelve a intentarlo. Consulta [RTSP no arranca](/es/ndi-camera/troubleshooting/#rtsp-error-503-o-inicio-lento).
- La resolución sigue el ajuste de la app (720p por defecto). Consulta [Ajustes de la cámara](/es/ndi-camera/camera-settings/#resolución).
