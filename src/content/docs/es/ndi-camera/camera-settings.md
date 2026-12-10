---
title: Ajustes de la cámara
description: Resolución, fotogramas por segundo, exposición, enfoque, balance de blancos, lentes, estabilización, HDR, espejo y orientación.
---

La mayoría de los ajustes están en dos sitios:

- los **chips de panel** encima de la barra inferior (**Cámara**, **Exposición**, **Zoom**, **Enfoque**…): toca un chip para abrir su panel y vuelve a tocarlo para cerrarlo;
- **Ajustes** (el chip del engranaje): resolución, fotogramas por segundo y opciones de vídeo.

También puedes cambiarlo todo desde la [página de control remoto](/es/ndi-camera/remote-control/).

## Resolución

**Ajustes → Resolución** (también disponible tocando el indicador de red durante el directo):

| Opción | Cuándo usarla |
|---|---|
| **720p · recomendado** (por defecto) | Funciona en la mayoría de redes Wi-Fi. |
| **1080p · Wi-Fi 5 GHz rápido** | Más nítida, necesita una Wi-Fi de 5 GHz rápida. |
| **4K · cable USB-C recomendado** | La más nítida, ideal con un adaptador Ethernet USB-C. Solo se ofrece si la lente actual admite 4K. |

La resolución se aplica a todas las salidas (NDI®, navegador y RTSP). Las resoluciones altas importan sobre todo para NDI, que necesita mucho ancho de banda. Consulta [Red](/es/ndi-camera/network/).

:::tip
Si usas la [fuente de navegador de OBS](/es/ndi-camera/obs/), ajusta su ancho y alto para que coincidan: 1280 × 720, 1920 × 1080 o 3840 × 2160.
:::

## Fotogramas por segundo y parpadeo

**Ajustes → Vídeo → Fotogramas por segundo**: **25**, **30** (por defecto), **50** o **60 fps**.

Las luces conectadas a la red eléctrica parpadean a la frecuencia de la red. Si los fotogramas por segundo no coinciden, puedes ver **parpadeo** o bandas que recorren la imagen.

| Dónde estás | Red eléctrica | Elige |
|---|---|---|
| Europa, África, la mayor parte de Asia, Australia | 50 Hz | **25** o **50 fps** |
| Norteamérica, parte de Sudamérica, Japón (este: 50 Hz, oeste: 60 Hz) | 60 Hz | **30** o **60 fps** |

50 y 60 fps dan un movimiento más fluido, pero consumen más batería y ancho de banda. Si la lente actual no alcanza la frecuencia elegida, la app indica **Esta cámara está limitada a … fps en esta resolución.**

## Exposición

Toca el chip **Exposición**. Tres modos:

- **Automático**: el iPhone ajusta el brillo solo. Usa la regla para aclarar u oscurecer la imagen (**Brillo** de −3 a +3 EV).
- **Bloqueo**: congela la exposición actual. El brillo ya no cambia cuando alguien pasa delante de la cámara. Ideal para un plano fijo.
- **Manual**: ajusta el **ISO** (sensibilidad) con el control deslizante y elige una velocidad de **Obturador** (de 1/25 a 1/2000 s). Al pasar a Manual, la app parte de los valores automáticos actuales, así la imagen no da saltos.

:::tip[Velocidad de obturación y parpadeo]
Con iluminación de 50 Hz, usa **1/50** o **1/100**. Con iluminación de 60 Hz, usa **1/60** o **1/120**. Sube el ISO si la imagen está demasiado oscura, pero un ISO más alto significa más ruido.
:::

Solo se ofrecen velocidades de obturación compatibles con los fotogramas por segundo: a 50 fps, por ejemplo, 1/25 no está disponible.

La exposición y el enfoque vuelven a **Automático** cada vez que abres la app.

## Enfoque

Toca el chip **Enfoque**:

- **Automático**: el iPhone mantiene nítido al sujeto. **Toca la imagen** para enfocar un punto concreto.
- **Bloqueo**: el enfoque se queda a la distancia actual. Útil cuando hay personas que se mueven delante de un sujeto fijo (un producto, una pizarra).
- **Manual**: ajusta la distancia de enfoque con la regla.

Activa **Focus peaking** en el panel **Ayudas** para ver qué está nítido. Consulta [Ayudas de imagen](/es/ndi-camera/assists/).

## Balance de blancos

El balance de blancos hace que los blancos se vean blancos con cualquier luz.

- Por defecto, el iPhone lo ajusta **automáticamente**.
- En la [página de control remoto](/es/ndi-camera/remote-control/), usa el control deslizante **White balance** para fijar una temperatura entre 2500 K (luz cálida, tungsteno) y 9000 K (sombra, luz fría), y el botón **Auto** para volver al modo automático.
- Para que la imagen sea un poco más cálida o más fría, también puedes usar el control **Calidez** del panel **Estilo**. Consulta [Estilos y LUT](/es/ndi-camera/looks-and-luts/).

:::tip
En rodajes multicámara, fija el mismo balance de blancos en todos los iPhone para que los colores coincidan.
:::

## Lentes y zoom

- Chip **Cámara** → **Lente**: elige entre las lentes de tu iPhone (gran angular, ultra gran angular, teleobjetivo… según el modelo).
- Botón **Cambiar de cámara** (abajo a la derecha): cámara frontal ↔ trasera.
- **Zoom**: usa los botones **Zoom -** / **Zoom +**, o el chip **Zoom** para una regla precisa.
- Botón **Linterna**: enciende la luz del iPhone (cámara trasera).

## Encuadre centrado

En los iPhone con una cámara frontal compatible, el panel **Cámara** muestra **Encuadre centrado (te mantiene en plano)**. Cuando está activado, la cámara te sigue y te mantiene en el encuadre mientras te mueves.

## Estabilización

**Ajustes → Vídeo → Estabilización**: **Desactivada** (por defecto), **Estándar** o **Cinemática**.

La estabilización suaviza las tomas temblorosas a mano, pero **añade un poco de retardo** y recorta ligeramente la imagen. En trípode, déjala **Desactivada**.

## HDR

**Ajustes → Vídeo → Vídeo HDR** amplía el rango entre las zonas oscuras y las claras, por ejemplo con una persona delante de una ventana. Solo disponible en las lentes y resoluciones que lo admiten.

## Espejo

**Ajustes → Vídeo → Reflejar la cámara frontal en la emisión** (activado por defecto). Cuando está activado, la imagen de la cámara frontal se envía como en un espejo, tal como te ves en el iPhone. Desactívalo si un texto detrás de ti (un cartel, el título de un libro) debe leerse correctamente.

## Orientación

**Ajustes → Vídeo → Orientación**:

- **Automático**: la emisión sigue la orientación del iPhone en el momento de iniciar el directo.
- **Siempre horizontal** o **Siempre vertical**: la app se queda en esa orientación.

Una vez iniciado el directo, la orientación queda **bloqueada**: la emisión no gira si inclinas el iPhone o lo dejas en horizontal. Para cambiarla, detén el directo, gira el iPhone y vuelve a empezar.

## Nombre de la cámara

**Ajustes → Nombre del dispositivo** es el nombre que aparece en OBS, vMix, Zoom y las herramientas NDI. Da un nombre distinto a cada iPhone para multicámara. Consulta [Multicámara](/es/ndi-camera/multicam/).
