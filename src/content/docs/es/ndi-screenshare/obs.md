---
title: OBS Studio
description: Añade la pantalla, la cámara, las fotos o un PDF de tu móvil a OBS Studio como fuente NDI® con el plugin gratuito DistroAV, o con el Web Viewer en Android.
---

OBS Studio no recibe NDI® por sí solo: necesita el plugin gratuito **DistroAV** (antes *obs-ndi*) y el **NDI Runtime**. Los instalas una sola vez y, a partir de ahí, tu móvil aparece en OBS como cualquier otra fuente.

```text
Phone (ScreenShare)  ──Wi-Fi──▶  Router  ──Wi-Fi or cable──▶  Computer (OBS + DistroAV)
```

En Android, también puedes prescindir de NDI y usar el enlace del [Web Viewer](/es/ndi-screenshare/web-viewer/) en una fuente Navegador (ver más abajo).

## 1. Instala DistroAV y el NDI Runtime

1. Sigue la [guía de instalación de DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) para tu sistema (Windows, macOS o Linux). Instala el plugin y te indica cómo obtener el **NDI Runtime**.
2. Reinicia OBS.
3. Comprueba: al hacer clic en **+** en **Fuentes**, la lista incluye ahora **NDI™ Source**.

:::caution[Firewall de Windows]
La primera vez que OBS recibe NDI, Windows puede preguntarte si quieres permitirlo en la red. Permítelo en **redes privadas** y asegúrate de que tu Wi-Fi está configurada como red **Privada**, no Pública.
:::

## 2. Empieza a compartir en el móvil

- **iPhone y iPad**: elige una fuente (por ejemplo **Pantalla**) y toca **Iniciar**, y luego **Iniciar transmisión** en el menú de iOS. Para Cámara, Fotos y PDF, toca **Iniciar cámara**, **Iniciar fotos** o **Iniciar PDF**.
- **Android**: elige una fuente en la barra inferior y toca **Start Streaming** (iniciar emisión).

El móvil y el ordenador deben estar en la **misma red Wi-Fi**.

## 3. Añade la fuente NDI en OBS

1. En **Fuentes**, haz clic en **+** y elige **NDI™ Source**. Ponle un nombre (por ejemplo "Móvil") y haz clic en **Aceptar**.
2. En **Source name**, selecciona tu móvil:
   - iPhone y iPad: « TU-DISPOSITIVO (Screenshare) »
   - Android: « TU-DISPOSITIVO (Android Screen) »
3. Haz clic en **Aceptar**. Aparece la imagen y la app muestra **1** en **Receptores NDI**.

El sonido (sonido de tus apps, micrófono) llega con la fuente NDI. Comprueba que la fuente no está silenciada en el **Mezclador de audio** de OBS.

:::tip[Añade la fuente una sola vez]
Deja la fuente NDI en tu escena. OBS no muestra nada mientras el móvil no comparte, y la imagen vuelve en cuanto empiezas de nuevo, sea cual sea la fuente (Pantalla, Cámara, Fotos o PDF).
:::

:::tip[Ajusta la imagen]
Haz clic derecho en la fuente y luego **Transformar → Ajustar a la pantalla**. La pantalla de un móvil compartida en vertical es estrecha: colócala a un lado de tu escena, o comparte en **Landscape** (horizontal) en Android.
:::

## ¿Sin NDI? El Web Viewer (Android)

En Android, la app también ofrece un enlace privado de **Web Viewer**, por ejemplo `http://192.168.1.42:8080/?k=…`. En OBS:

1. En **Fuentes**, haz clic en **+** y elige **Navegador**.
2. En **URL**, pega el enlace completo copiado de la app (con el final `?k=…`).
3. Ajusta **Ancho** a 1920 y **Alto** a 1080 (o 1080 × 1920 para una emisión en vertical).
4. Marca **Controlar audio mediante OBS** para tener el sonido en OBS.

Consulta [Web Viewer](/es/ndi-screenshare/web-viewer/) para más detalles. El Web Viewer no existe en iPhone ni en iPad.

## ¿La fuente no aparece en la lista?

- ¿Has empezado a compartir en el móvil?
- ¿Misma red Wi-Fi, sin aislamiento de clientes (redes de invitados)?
- Firewall: ¿OBS está permitido en redes privadas?
- En iPhone y iPad: ¿está activada la **Red local** para ScreenShare en los **Ajustes** de iOS?

Lista de comprobación completa: [Solución de problemas](/es/ndi-screenshare/troubleshooting/).
