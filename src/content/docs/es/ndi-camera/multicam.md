---
title: Multicámara
description: Usa varios iPhone a la vez con nombres únicos y el tally.
---

Usa varios iPhone como configuración multicámara: un plano general, un primer plano, una vista cenital… Cada iPhone ejecuta Stream Studio NDI Camera y aparece como una fuente independiente.

## 1. Da a cada iPhone un nombre único

Abre **Ajustes → Nombre del dispositivo** en cada iPhone y ponle un nombre claro y distinto, por ejemplo:

- `Cam 1 – General`
- `Cam 2 – Presentador`
- `Cam 3 – Mesa`

Es el nombre que aparece en OBS, vMix, Zoom y las herramientas NDI®. Las instalaciones nuevas ya reciben un nombre único (« Stream Studio Cam » seguido de 3 caracteres), pero un nombre claro te ahorra tiempo en el rodaje.

## 2. Elige cómo conectarte

| | NDI | Enlace de navegador |
|---|---|---|
| **Encontrar las cámaras** | Por nombre, en la lista NDI de tu software | Un enlace por iPhone (cada uno tiene su propia dirección IP) |
| **Tally** | Sí | No |
| **Red** | Exigente: unos 45 / 100 / 400 Mbit/s por cámara en 720p / 1080p / 4K | Ligera: unos pocos Mbit/s por cámara |
| **Ideal para** | vMix, TriCaster, OBS con DistroAV, en una red por cable o una buena red de 5 GHz | OBS en una Wi-Fi normal |

:::caution[Suma el ancho de banda]
Con NDI, tres iPhone en 1080p necesitan unos 300 Mbit/s en la misma red. Usa 720p, Wi-Fi de 5 GHz o [adaptadores Ethernet USB-C](/es/ndi-camera/network/#la-opción-más-fiable-un-adaptador-ethernet-usb-c).
:::

## 3. Usa el tally

Con NDI, cuando tu software envía el tally:

- un **borde rojo** en el iPhone (y **Al aire** en la insignia) significa que esta cámara está **en directo en la salida de programa**;
- un **borde verde** significa que está en **previo**, lista para entrar.

La persona que está delante de la cámara sabe a qué iPhone mirar. La [página de control remoto](/es/ndi-camera/remote-control/) muestra el mismo estado (**ON AIR** / **PREVIEW**).

## Consejos

- Configura los **mismos fotogramas por segundo** en todos los iPhone (25/50 fps en países de 50 Hz, 30/60 fps en países de 60 Hz).
- Iguala los colores: balance de blancos fijo, exposición bloqueada y el mismo estilo. Consulta [Estilos y LUT](/es/ndi-camera/looks-and-luts/#igualar-varias-cámaras).
- Abre una pestaña de [control remoto](/es/ndi-camera/remote-control/) por iPhone en un ordenador o una tableta para ajustar todas las cámaras desde un solo sitio.
- Conecta todos los iPhone a la corriente en sesiones largas.
