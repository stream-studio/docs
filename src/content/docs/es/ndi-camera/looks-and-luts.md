---
title: Estilos y LUT
description: Ajustes de color predefinidos, retoques, suavizado de piel e importación de tu propia LUT .cube.
---

El panel **Estilo** cambia los colores de tu imagen. Los estilos se aplican a **todo lo que envías** (NDI®, navegador, RTSP) y ves el resultado en la vista previa del iPhone.

Toca el chip **Estilo** para abrir el panel.

:::note[Captura de pantalla]
<!-- SCREENSHOT: the Look panel open on the iPhone, with presets, sliders and the LUT menu -->
Captura de pantalla próximamente.
:::

## Ajustes predefinidos

Toca uno: **Natural** (sin efecto), **Vívido**, **Cálido**, **Frío**, **Película**, **B/N**, **Noir**.

## Retoques

Afina la imagen con los controles deslizantes:

- **Contraste**
- **Saturación** (intensidad del color)
- **Brillo**
- **Calidez** (colores más fríos / más cálidos)

La flecha junto a cada control lo restablece. El botón **Restablecer** devuelve todo el estilo a neutro.

## Suavizado de piel

El control **Suavizado de piel** suaviza la piel y aclara ligeramente la imagen. Con poco basta: empieza bajo.

## Importar una LUT

Una LUT (Look-Up Table) es una corrección de color guardada en un archivo, a menudo creada en DaVinci Resolve, Premiere o Final Cut. La app acepta **LUT 3D en formato `.cube`**.

1. Guarda el archivo `.cube` en tu iPhone, por ejemplo en la app **Archivos** (AirDrop, iCloud Drive, adjunto de correo…).
2. En el panel **Estilo**, toca el botón **LUT: ninguna**.
3. Elige **Importar una LUT .cube…** y selecciona el archivo.
4. La LUT se aplica. Usa el control junto a su nombre para ajustar la **intensidad** (de nada a completa).

Las LUT importadas se quedan en el iPhone. Abre el mismo menú para cambiar entre ellas, elige **Ninguna** para desactivar la LUT, o **Eliminar** la actual.

:::caution
Si ves **Este archivo no es una LUT 3D .cube válida.**, probablemente el archivo es una LUT 1D o tiene otro formato. Expórtalo de nuevo como LUT 3D `.cube`.
:::

:::tip[Estilo y LUT desde el control remoto]
En la [página de control remoto](/es/ndi-camera/remote-control/) puedes cambiar de ajuste predefinido, elegir una LUT importada y ajustar el suavizado de piel sin tocar el iPhone.
:::

## Igualar varias cámaras

Cuando grabas con varios iPhone (o con un iPhone y otra cámara):

1. Configura los mismos **fotogramas por segundo** y un **balance de blancos** fijo en todas las cámaras. Consulta [Ajustes de la cámara](/es/ndi-camera/camera-settings/).
2. Usa la exposición en **Bloqueo** o **Manual** para que el brillo no varíe.
3. Aplica el **mismo estilo o LUT** en todos los iPhone.
4. Compara las cámaras una al lado de otra en tu software y ajusta **Calidez** y **Brillo** en cada una hasta que coincidan.

Tu estilo se guarda: seguirá ahí la próxima vez que abras la app.
