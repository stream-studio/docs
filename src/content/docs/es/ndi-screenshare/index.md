---
title: NDI ScreenShare
description: Envía la pantalla, la cámara, las fotos o un PDF de tu móvil a OBS, vMix o Wirecast como fuente NDI® por Wi-Fi. Sin cables ni capturadora.
sidebar:
  label: Descripción general
---

**NDI ScreenShare** (llamada **ScreenShare** en iPhone y iPad) convierte tu móvil en una fuente NDI® en tu red local. Tu ordenador recibe la imagen por Wi-Fi, sin cables ni capturadora, en OBS Studio, vMix, Wirecast o cualquier app que reciba NDI.

## Cuatro fuentes, una app

Elige qué enviar. Tu software de producción siempre ve la **misma fuente NDI**, compartas lo que compartas.

| Fuente | Qué envía | Sonido |
|---|---|---|
| **Pantalla** | Todo lo que hay en tu pantalla: apps, juegos, presentaciones | Sonido de tus apps (y tu voz en iPhone si activas el micrófono) |
| **Cámara** | Cámara frontal o trasera, en directo, en 1080p | Micrófono del móvil (opcional) |
| **Fotos** | Un pase de diapositivas con fotos de tu fototeca, en 1080p | Ninguno |
| **PDF** | Tus diapositivas, página a página, en 1080p | Ninguno |

Detalles de cada fuente: [Las cuatro fuentes](/es/ndi-screenshare/sources/).

## iPhone/iPad o Android: qué cambia

| | iPhone y iPad | Android |
|---|---|---|
| **Nombre de la app** | ScreenShare | NDI ScreenShare |
| **Nombre de la fuente NDI** | « TU-DISPOSITIVO (Screenshare) » | « TU-DISPOSITIVO (Android Screen) » |
| **Iniciar la pantalla compartida** | Desde el menú **Iniciar transmisión** de iOS | Botón **Start Streaming** (iniciar emisión) y luego el aviso de captura de pantalla de Android |
| **Pantalla compartida en segundo plano** | Sí, puedes salir de la app | Sí, una notificación indica que estás en directo |
| **Cámara, Fotos, PDF** | Mantén la app abierta | Siguen emitiendo en segundo plano |
| **Web Viewer (enlace de navegador)** | No | Sí, consulta [Web Viewer](/es/ndi-screenshare/web-viewer/) |

La primera parte del nombre de la fuente NDI es el nombre de red de tu dispositivo, así que cambia de un móvil a otro. La parte entre paréntesis es siempre la misma.

## Qué necesitas

- Un móvil o una tableta con la app instalada: iPhone o iPad con iOS 17.5 o posterior, o Android 12 o posterior.
- Un ordenador en la **misma red** que el móvil (la misma Wi-Fi, idealmente de 5 GHz; el ordenador también puede ir por cable al mismo router).
- NDI en el ordenador:
  - **OBS Studio**: el plugin gratuito **DistroAV** y el **NDI Runtime**. Consulta [OBS Studio](/es/ndi-screenshare/obs/).
  - **vMix** y **Wirecast**: no hay nada que instalar, reciben NDI de serie. Consulta [vMix y Wirecast](/es/ndi-screenshare/vmix-wirecast/).
- Cuando la app lo pida, permite el acceso a la **Red local** (iPhone/iPad). Sin él, tu ordenador no puede encontrar el móvil.

## Empieza en un momento

### En iPhone y iPad

1. Abre **ScreenShare**. La primera vez, la introducción pide acceso a la **Red local**: toca **Permitir red local**.
2. Conecta el iPhone y el ordenador a la misma red Wi-Fi.
3. Elige la tarjeta **Pantalla** y toca **Iniciar**. Se abre el menú de transmisión de iOS: elige **ScreenShare**, activa el micrófono si quieres enviar tu voz y toca **Iniciar transmisión**.
4. En el ordenador, añade una fuente NDI y elige « TU-DISPOSITIVO (Screenshare) ». En OBS: **Fuentes → + → NDI™ Source**. Consulta [OBS Studio](/es/ndi-screenshare/obs/).
5. La app muestra **EN DIRECTO** y el número de **Receptores NDI**. ¡Ya estás en directo!

Para detener, toca **Detener** en la app o el indicador rojo de grabación en la parte superior de la pantalla.

### En Android

1. Abre **NDI ScreenShare** y elige **Screen** (pantalla) en la barra inferior.
2. Conecta el móvil y el ordenador a la misma red Wi-Fi.
3. Elige **Portrait** (vertical) o **Landscape** (horizontal) y toca **Start Streaming**.
4. La primera vez, la app explica **Sound of your apps** (sonido de tus apps): toca **Allow** (permitir) para enviar el sonido de tus apps, o **Continue without sound** (continuar sin sonido). Después acepta el aviso de captura de pantalla de Android.
5. En el ordenador, añade una fuente NDI y elige « TU-DISPOSITIVO (Android Screen) ». ¿Tu software no tiene NDI? Usa el enlace del [Web Viewer](/es/ndi-screenshare/web-viewer/).
6. La app muestra el número de **NDI receivers** (receptores NDI) y de **Web viewers** (espectadores web). Mientras estás en directo, una notificación permanece visible con un botón **Stop**.

:::tip[Activa No molestar]
Cuando compartes tu pantalla, las notificaciones que aparecen también se envían. Activa **No molestar** antes de entrar en directo.
:::

:::note[Versión gratuita]
La app es gratuita y todas las fuentes funcionan. La versión gratuita añade una marca de agua a la imagen; [ScreenShare Pro](/es/ndi-screenshare/pro/) la quita.
:::

## Siguientes pasos

- [OBS Studio](/es/ndi-screenshare/obs/): instala DistroAV y añade la fuente NDI.
- [vMix y Wirecast](/es/ndi-screenshare/vmix-wirecast/): añade una entrada NDI.
- [Web Viewer](/es/ndi-screenshare/web-viewer/) (Android): mira la emisión en cualquier navegador, o en OBS sin NDI.
- [Solución de problemas](/es/ndi-screenshare/troubleshooting/): fuente no visible, retardo, sin sonido, marca de agua.

---

NDI® es una marca registrada de Vizrt NDI AB.
