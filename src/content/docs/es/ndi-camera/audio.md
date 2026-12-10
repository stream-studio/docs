---
title: Audio
description: Elige el micrófono, usa AirPods o un micro con cable, silencia y recibe el sonido en OBS.
---

Stream Studio NDI Camera puede enviar el sonido junto con el vídeo. El micrófono es **opcional**: si rechazaste el acceso al micrófono, puedes emitir igualmente solo con vídeo.

## Elegir el micrófono

1. Toca el chip **Audio**.
2. Abre el menú **Microphone** y elige:
   - **Automático**: iOS elige la entrada (por ejemplo, tus AirPods en cuanto se conectan). Debajo se muestra el nombre del micrófono en uso.
   - **iPhone · micro frontal**, **iPhone · micro trasero** o **iPhone · micro inferior**: uno de los micrófonos integrados del iPhone. Usa el que esté orientado hacia la persona que habla.
   - **Auriculares con cable**, un micrófono o interfaz de audio USB-C, o tus **AirPods** por su nombre.
3. ¿Has conectado un micrófono nuevo? Toca **Refresh** para actualizar la lista.

Si el micrófono elegido se desconecta (AirPods de vuelta en su estuche…), la app vuelve a **Automático**.

El vúmetro a la derecha de la pantalla indica que está entrando sonido.

:::note[Captura de pantalla]
<!-- SCREENSHOT: the Audio panel with the Microphone menu open (Automatic, iPhone · front mic, AirPods…) -->
Captura de pantalla próximamente.
:::

## AirPods y micrófonos Bluetooth

Los AirPods y otros auriculares Bluetooth funcionan como micrófonos inalámbricos, algo muy práctico cuando la persona que habla está a unos metros del iPhone.

- Conéctalos al iPhone como siempre y elígelos en el menú **Microphone** (o deja **Automático**).
- Los micrófonos Bluetooth tienen peor calidad de sonido que los micrófonos integrados del iPhone o un micro con cable, y añaden un poco de retardo. Para el mejor sonido, usa un micrófono con cable USB-C o Lightning.

## Silenciar

Toca el **botón del micrófono** abajo a la izquierda. Cuando está rojo y tachado, el sonido está silenciado. También puedes silenciar desde el [control remoto](/es/ndi-camera/remote-control/) con el botón **Mic**.

## Sonido en OBS

- **Fuente de navegador**: marca **Controlar audio mediante OBS** en las propiedades de la fuente. El sonido aparece entonces en el **Mezclador de audio** de OBS. Sin esta opción, OBS no captura el sonido.
- **Fuente NDI®**: el sonido llega con la imagen automáticamente.

:::tip[¿Sonido desincronizado?]
Si el sonido va por delante o por detrás de la imagen, usa **Propiedades avanzadas de audio** en OBS (clic derecho en la fuente en el Mezclador de audio) y ajusta el **Desfase de sincronización**.
:::

## Sonido en otros programas

- **vMix, Wirecast, TriCaster**: la entrada NDI incluye el sonido.
- **Zoom, Teams, Meet**: consulta [Zoom, Teams, Meet](/es/ndi-camera/zoom-teams-meet/#sonido).
- **Página del navegador**: si el navegador bloquea la reproducción automática con sonido, haz clic en **▶ Play**.

¿Sigues sin sonido? Consulta [Solución de problemas](/es/ndi-camera/troubleshooting/#sin-sonido).
