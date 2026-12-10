---
title: Control remoto
description: Controla la cámara de tu iPhone desde una tableta, un segundo teléfono o un ordenador con la página /control.
---

Una vez que tu iPhone está en el trípode, no necesitas tocarlo. Abre la **página de control remoto** en cualquier dispositivo de la misma red y contrólalo todo desde allí.

## Abrir el control remoto

1. Abre Stream Studio NDI Camera en el iPhone (no hace falta que el directo esté activo).
2. En una tableta, otro teléfono o un ordenador **de la misma red**, abre el enlace que aparece en **Ajustes → Páginas del navegador → Control remoto**, por ejemplo:

   ```
   http://192.168.1.42:8080/control
   ```

   Durante el directo, también aparece en la tarjeta **Conecta tu software**.

:::note[Captura de pantalla]
<!-- SCREENSHOT: the remote control page on a phone, with the preview, ON AIR badge, battery and the controls -->
Captura de pantalla próximamente.
:::

:::tip[Añádela a tu pantalla de inicio]
En un iPad o iPhone, abre la página en Safari y toca **Compartir → Añadir a pantalla de inicio**. Se abre como una app, a pantalla completa.
:::

## Qué puedes hacer

La página de control remoto se muestra en inglés; estos son sus controles.

### Directo y estado

- **Start live / Stop live**: iniciar o detener el directo. Para detenerlo hay que confirmar (**Stop the live?**) y así evitar accidentes.
- **Insignia** junto al nombre de la cámara: **OFF**, **LIVE**, **ON AIR** (tally rojo), **PREVIEW** (tally verde) o **PAUSED** (cámara interrumpida, por ejemplo por una llamada).
- Nivel de **Battery** (batería), con un ⚡ cuando se está cargando.
- **NDI**: número de receptores NDI®. **Browsers**: número de espectadores en navegador.
- **Quality**: la resolución actual (720p, 1080p, 4K).
- **Temp.**: el estado de temperatura del iPhone (**OK**, **Warm**, **Hot**, **Critical**).

### Vista previa

Una vista previa en directo de la cámara, con un borde rojo o verde según el tally. Empieza con el directo (**Live is off · the preview starts with the live**). Desmarca **Show preview** abajo para ahorrar batería y ancho de banda.

### Cámara

- **⇄ Camera**: cambiar entre la cámara frontal y la trasera.
- **Torch**: encender o apagar la luz (si la cámara tiene).
- **Mic**: silenciar o activar el micrófono (**Mic on** / **Mic off**).
- **Lens**: elegir la lente (gran angular, ultra gran angular, teleobjetivo… según tu iPhone).
- Control deslizante **Zoom**.
- Control **Exposure** (brillo, en modo automático) y **Exposure mode**: **Auto**, **Lock** o **Manual**. En Manual, ajusta el **ISO** y la velocidad de **Shutter** (obturador).
- **Focus**: **Auto**, **Lock** o **Manual** con un control deslizante.
- **White balance**: un control de temperatura en Kelvin (de 2500 K a 9000 K) y un botón **Auto**.

### Estilo

- Ajustes predefinidos **Look**: Natural, Vivid, Warm, Cool, Film, B&W, Noir.
- **LUT**: elige una de las LUT importadas en el iPhone, o **None**.
- **Skin smoothing** (suavizado de piel).

### Vídeo

- **Frame rate**: 25, 30, 50 o 60 fps.
- **Stabilization**: Off, Standard o Cinematic.
- **HDR**, **Mirror front** y **Center Stage** (si tu iPhone los admite).

Todos estos ajustes se explican en [Ajustes de la cámara](/es/ndi-camera/camera-settings/) y [Estilos y LUT](/es/ndi-camera/looks-and-luts/).

## Consejos

- Usa una **tableta o un segundo teléfono** como mando: cabe junto a tu ordenador o en tu mano durante el rodaje.
- El dispositivo debe estar en la **misma red** que el iPhone. Si ves **Camera unreachable · reconnecting…**, comprueba la Wi-Fi y que la app está abierta en el iPhone.
- Varias personas pueden abrir el control remoto a la vez. Todos ven cada cambio.
- Los cambios hechos en el iPhone también aparecen en la página de control remoto.
- Mantén la app en primer plano en el iPhone. Si la app pasa a segundo plano mientras el directo está detenido, la página se desconecta hasta que vuelvas a abrir la app.
