---
title: Web Viewer (Android)
description: Mira la emisión de tu móvil Android en cualquier navegador web o en una fuente Navegador de OBS, con un enlace privado. Sin necesidad de NDI®.
---

:::note[Solo Android]
El Web Viewer está disponible en **NDI ScreenShare para Android**. No existe en iPhone ni en iPad: allí, usa NDI® ([OBS Studio](/es/ndi-screenshare/obs/), [vMix y Wirecast](/es/ndi-screenshare/vmix-wirecast/)).
:::

El **Web Viewer** muestra tu emisión en un navegador web, al mismo tiempo que NDI. No hay nada que instalar: funciona en Chrome, Edge, Safari o Firefox en un ordenador, una tableta u otro móvil, y en una **fuente Navegador de OBS**. Resulta práctico cuando NDI no está disponible, o para mostrar la emisión a alguien que está en la sala.

## Tu enlace privado

La tarjeta **Web Viewer** de la app muestra tu enlace, por ejemplo:

```text
http://192.168.1.42:8080/?k=Ab3dEf…
```

- `192.168.1.42` es la dirección del móvil en tu Wi-Fi.
- `8080` es el puerto del Web Viewer.
- `?k=…` es tu **clave privada**. **Private link: only people with this link can watch.** (enlace privado: solo quienes tengan este enlace pueden verlo). Sin la clave, el navegador solo muestra **Access key required**.

El enlace funciona mientras estás emitiendo. No cambia de una sesión a otra, así que puedes guardarlo en OBS o como marcador. Si el móvil obtiene una nueva dirección en la red (nueva Wi-Fi, reinicio del router), el principio del enlace cambia: vuelve a copiarlo.

:::tip[Conserva la clave]
Copia siempre el enlace **completo** con el botón **Copy** (copiar). No quites el final `?k=…`.
:::

## Míralo en un navegador

1. En el móvil, empieza a emitir (**Start Streaming**).
2. En la tarjeta **Web Viewer**, toca **Copy** y envía el enlace al ordenador (correo, mensajería…), o escríbelo.
3. Abre el enlace en un navegador, en un dispositivo conectado a la **misma red Wi-Fi**.
4. Aparece la imagen. Si el navegador muestra **▶ Click to Play**, haz clic (a veces los navegadores bloquean la reproducción con sonido hasta que haces clic).

La tarjeta muestra cuántos espectadores están conectados (**1 viewer connected**), y el contador **Web viewers** aparece bajo la vista previa. Hasta **4 espectadores** pueden verlo a la vez.

## Úsalo en OBS (sin NDI)

1. En **Fuentes**, haz clic en **+** y elige **Navegador**.
2. En **URL**, pega el enlace completo.
3. Ajusta **Ancho** y **Alto** según la emisión: **1920 × 1080** en horizontal y para Fotos y PDF, **1080 × 1920** para la pantalla o la cámara en vertical.
4. Marca **Controlar audio mediante OBS** para tener el sonido en OBS.
5. Haz clic en **Aceptar**.

El mismo enlace funciona en vMix como entrada **Web Browser**.

## Crea un enlace nuevo

¿Le diste el enlace a alguien y quieres cortarle el acceso? Detén la emisión y toca **New link** (enlace nuevo) en la tarjeta Web Viewer. El enlace anterior deja de funcionar. (**New link** está desactivado mientras emites). No olvides actualizar la URL en OBS.

## ¿Web Viewer o NDI?

| | Web Viewer | NDI® |
|---|---|---|
| **Qué instalar en el ordenador** | Nada | DistroAV + NDI Runtime para OBS; nada para vMix, Wirecast |
| **Funciona en** | Cualquier navegador, fuente Navegador de OBS, Web Browser de vMix | OBS (con DistroAV), vMix, Wirecast, NDI Tools… |
| **Red** | Más ligera (vídeo comprimido) | Necesita más ancho de banda |
| **Retardo** | Bajo | El más bajo |
| **Espectadores** | Hasta 4 | Varios receptores NDI |

## Si no funciona

- **Connect your phone to Wi-Fi to get the Web Viewer link.** El móvil no está conectado a una Wi-Fi: el Web Viewer solo funciona en una red local.
- **Access key required**: el enlace se ha cortado. Vuelve a copiar el enlace completo desde la app.
- **Disconnected. Reconnecting...**: se ha detenido la emisión o el móvil ha perdido la Wi-Fi. Vuelve a emitir; la página se reconecta sola.
- La página no carga en absoluto: comprueba que el ordenador está en la **misma Wi-Fi** y que la red no aísla los dispositivos (Wi-Fi de invitados). Consulta [Solución de problemas](/es/ndi-screenshare/troubleshooting/).
