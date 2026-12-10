---
title: Stream Studio NDI Camera
description: Convierte tu iPhone en una cámara en directo para OBS, vMix, Zoom y más, por NDI®, un enlace de navegador o RTSP.
sidebar:
  label: Descripción general
---

**Stream Studio NDI Camera** convierte tu iPhone en una cámara inalámbrica en directo. Tu ordenador recibe la imagen por tu red local, sin cables ni capturadora. Úsala en OBS Studio, vMix, Wirecast, TriCaster, Zoom, Teams, Meet, VLC o, simplemente, en un navegador web.

:::note[Captura de pantalla]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
Captura de pantalla próximamente.
:::

## Tres formas de recibir la imagen

La app envía la imagen de tres formas **a la vez**. Elige la que mejor se adapte a tu software.

| | Enlace de navegador (WebRTC) | NDI® | RTSP |
|---|---|---|---|
| **Dirección** | `http://IP:8080` | Se muestra por su nombre, p. ej. « Stream Studio Cam A1B » | `rtsp://IP:8554/preview` |
| **Qué instalar en el ordenador** | Nada | Integrado en vMix, Wirecast, TriCaster. OBS necesita el plugin DistroAV + NDI Runtime. Zoom/Teams/Meet necesitan NDI Tools. | Nada (VLC o tu codificador) |
| **Retardo (latencia)** | Bajo | El más bajo | Mayor (depende del reproductor) |
| **Tally** | No | Sí (borde rojo / verde) | No |
| **Red necesaria** | Unos pocos Mbit/s | Unos 45 Mbit/s (720p), 100 Mbit/s (1080p), 400 Mbit/s (4K) por receptor | Unos pocos Mbit/s |
| **Ideal para** | OBS, cualquier navegador, montajes rápidos | Producciones multicámara, vMix, TriCaster | VLC, codificadores hardware, grabadores |

:::tip[¿No lo tienes claro? Empieza con el enlace de navegador]
Funciona en todas partes sin instalar nada y necesita poco ancho de banda. Puedes pasar a NDI más adelante.
:::

## Qué necesitas

- Un iPhone con **Stream Studio NDI Camera** instalada.
- Un ordenador (o tableta, o TV box) en la **misma red** que el iPhone:
  - la misma red Wi-Fi (mejor de 5 GHz), **o**
  - un **adaptador Ethernet USB-C** conectado al iPhone y un cable hasta tu router. Es la opción más fiable.
- Cuando la app lo pida, permite el acceso a la **Cámara**, la **Red local** y (opcionalmente) el **Micrófono**. Sin el permiso de red local, tu ordenador no puede encontrar el iPhone.

## Empieza en 2 minutos

1. Abre la app. La primera vez, elige **dónde quieres ver tu iPhone** (OBS Studio; vMix, Wirecast, TriCaster; Zoom, Teams, Meet; o VLC u otro reproductor RTSP) y acepta los permisos.
2. Conecta el iPhone y el ordenador a la misma red Wi-Fi.
3. Toca el botón grande **En directo** en la parte inferior de la pantalla. La insignia de arriba muestra **LIVE** y el nombre de tu cámara.
4. Aparece una tarjeta **Conecta tu software** con los pasos exactos y el enlace para el software que elegiste. Síguela:
   - **OBS**: añade una fuente Navegador con el enlace `http://IP:8080`. Consulta [OBS Studio](/es/ndi-camera/obs/).
   - **vMix, Wirecast, TriCaster**: añade una entrada NDI. Consulta [vMix, Wirecast, TriCaster](/es/ndi-camera/vmix-wirecast-tricaster/).
   - **Zoom, Teams, Meet**: usa NDI Webcam. Consulta [Zoom, Teams, Meet](/es/ndi-camera/zoom-teams-meet/).
   - **VLC**: abre el enlace RTSP. Consulta [RTSP y VLC](/es/ndi-camera/rtsp-vlc/).
5. En cuanto tu software se conecta, la insignia muestra **1 conectado(s)**. ¡Estás en directo!

:::tip
Toca el icono de compartir junto a un enlace para enviarlo a tu ordenador (AirDrop, Mensajes, correo…). Es más rápido que escribir una dirección IP.
:::

## Encuentra tus enlaces más tarde

Los enlaces están siempre en **Ajustes → Páginas del navegador**:

- **Vista previa OBS / navegador**: `http://IP:8080`
- **Control remoto**: `http://IP:8080/control`

`IP` es la dirección de tu iPhone en la red local, por ejemplo `192.168.1.42`. La app la rellena por ti.

## La pantalla principal de un vistazo

- **Arriba a la izquierda**: estado. **Listo · « nombre »** antes del directo; **LIVE · nombre**, el número de receptores y el indicador de red durante el directo.
- **Arriba a la derecha**: el botón **?** abre esta ayuda.
- **Barra inferior**: silenciar el micrófono, cuadrícula, linterna · botón **En directo** · zoom −, zoom +, cambiar de cámara.
- **Chips de panel** encima: **Cámara**, **Audio**, **Exposición**, **Zoom**, **Enfoque**, **Estilo**, **Ayudas**, **Teleprompter** y **Ajustes**.

## Siguientes pasos

- [Ajustes de la cámara](/es/ndi-camera/camera-settings/): resolución, fotogramas por segundo, exposición, enfoque.
- [Control remoto](/es/ndi-camera/remote-control/): controla el iPhone desde una tableta u otro teléfono.
- [Red](/es/ndi-camera/network/): consigue una imagen fluida sin fotogramas perdidos.
- [Solución de problemas](/es/ndi-camera/troubleshooting/): cámara no encontrada, imagen negra, parpadeo…
