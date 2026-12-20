---
title: Las cuatro fuentes
description: Comparte tu pantalla, tu cámara con sonido, un pase de fotos o diapositivas en PDF como fuente NDI®, en iPhone, iPad y Android.
---

NDI ScreenShare envía **una sola fuente a la vez**. Elígela antes de empezar: mientras estás en directo, el selector de fuente está bloqueado (**Detén la emisión para cambiar de fuente.** en iPhone, **Stop streaming to change the source.** en Android).

Sea cual sea la fuente, tu software ve la **misma fuente NDI**: puedes pasar de la pantalla a un PDF sin tocar OBS ni vMix.

## Pantalla

Todo lo que hay en tu pantalla: apps, juegos, presentaciones, con el sonido de tus apps.

### En iPhone y iPad

1. Elige la tarjeta **Pantalla** y toca **Iniciar**.
2. Se abre el menú de transmisión de iOS. Elige **ScreenShare**.
3. Para enviar también tu voz, activa el **micrófono** en este menú.
4. Toca **Iniciar transmisión**. Tras una breve cuenta atrás, se envía todo lo que hay en tu pantalla.

Ahora puedes salir de la app y abrir la que quieras mostrar: la pantalla se sigue compartiendo. Para detener, vuelve a ScreenShare y toca **Detener**, o toca el indicador rojo en la parte superior de la pantalla y detén la transmisión.

:::caution[Imagen negra en algunas apps]
Las apps que protegen sus vídeos (la mayoría de servicios de streaming) envían una imagen negra: es su protección anticopia, no un error.
:::

### En Android

1. En la barra inferior, elige **Screen** (pantalla).
2. Elige **Portrait** (vertical) o **Landscape** (horizontal), según cómo vayas a sujetar el móvil.
3. Toca **Start Streaming** (iniciar emisión).
4. La primera vez, la pantalla **Sound of your apps** (sonido de tus apps) explica por qué Android necesita el permiso de micrófono para capturar el sonido de tus apps. No se graba nada: el sonido va directamente a tu receptor. Toca **Allow** (permitir), o **Continue without sound** (continuar sin sonido) para compartir solo la imagen.
5. Acepta el aviso de captura de pantalla de Android.

Mientras estás en directo, una notificación (**Sharing your screen**) permanece visible; su botón **Stop** finaliza la emisión. Android también puede detener la captura por sí mismo, por ejemplo desde el indicador de la barra de estado o al bloquear el móvil.

:::note
Algunas apps no permiten que Android capture su sonido o su imagen. En ese caso, aparecen en silencio o en negro en la emisión.
:::

## Cámara

La cámara frontal o trasera, en directo en 1080p, con el micrófono del móvil.

1. Elige **Cámara**.
2. Elige **Cámara frontal** o **Cámara trasera**. En Android, elige también **Portrait** o **Landscape**.
3. Elige **Sonido activado** o **Sonido desactivado**.
4. Toca **Iniciar cámara** (iPhone/iPad) o **Start Streaming** (Android). La vista previa aparece cuando empieza la emisión.

La primera vez, la app pide acceso a la **cámara** y al **micrófono**. Si rechazas el micrófono, puedes emitir igualmente sin sonido; la app muestra **Activar sonido** para que puedas permitirlo más tarde. Si se rechazó el acceso a la cámara, la app muestra **Se necesita acceso a la cámara para esta fuente. Puedes permitirlo en los ajustes de la app.** con un botón para abrir los ajustes.

:::tip[¿Necesitas controles de cámara profesionales?]
Para enfoque y exposición manuales, balance de blancos, zoom y 4K, usa nuestra app [NDI Camera](/es/ndi-camera/).
:::

## Fotos

Un pase de diapositivas que controlas desde el móvil.

1. Elige **Fotos**, luego **Elegir fotos**, y selecciónalas en tu fototeca o galería.
2. Toca **Iniciar fotos** (iPhone/iPad) o **Start Streaming** (Android).
3. Usa **Anterior** y **Siguiente** para cambiar de foto. El contador indica dónde estás, por ejemplo **Foto 2 / 8**.

Cada foto se envía en **1920 × 1080**, centrada sobre un fondo negro (las fotos en vertical tienen bandas negras a los lados). Usa **Cambiar fotos** para elegir otra selección.

## PDF

Presenta un PDF como diapositivas: pasa las páginas desde tu móvil y el receptor muestra la página actual en 1080p.

1. Elige **PDF**, luego **Abrir un PDF**, y elige tu archivo (app Archivos, Google Drive…).
2. Toca **Iniciar PDF** (iPhone/iPad) o **Start Streaming** (Android).
3. Usa **Anterior** y **Siguiente** para pasar las páginas (**Página 3 / 12**).

Cada página se envía en **1920 × 1080**, centrada en la imagen (bandas blancas en iPhone y iPad, negras en Android). Exporta tus diapositivas a PDF desde PowerPoint, Keynote o Google Slides en **16:9** para llenar toda la imagen. Usa **Abrir otro PDF** para cambiar de archivo.

Si ves **No se ha podido abrir este PDF (archivo protegido o dañado).**, quita la protección con contraseña o vuelve a exportar el PDF.

## Bueno saberlo

- **En iPhone y iPad**, la Cámara, las Fotos y el PDF los envía la propia app: mantén ScreenShare **abierta y en primer plano**. Solo la fuente **Pantalla** sigue funcionando cuando sales de la app.
- **En Android**, todas las fuentes siguen emitiendo en segundo plano. La notificación indica qué se está enviando (**Sharing your screen**, **Streaming your camera**, **Streaming photos / PDF**) y tiene un botón **Stop**.
- La versión gratuita añade una marca de agua a todas las fuentes. Consulta [ScreenShare Pro](/es/ndi-screenshare/pro/).
