---
title: vMix, Wirecast, TriCaster
description: Añade tu iPhone como entrada NDI® en vMix, Wirecast o TriCaster.
---

vMix, Wirecast y TriCaster admiten NDI® de serie: **no hay nada que instalar**. Tu iPhone aparece como una fuente NDI en la red.

## Antes de empezar

- El iPhone y el ordenador están en la **misma red**. NDI necesita una conexión rápida: Wi-Fi de 5 GHz o un adaptador Ethernet USB-C. Consulta [Red](/es/ndi-camera/network/).
- Stream Studio NDI Camera está abierta en el iPhone.

## Pasos

1. En el iPhone, toca **En directo**. La insignia muestra **LIVE** y el nombre de tu cámara, por ejemplo « Stream Studio Cam A1B ».
2. En tu software, añade una entrada NDI:
   - **vMix**: **Add Input → NDI** y selecciona « Stream Studio Cam A1B ».
   - **Wirecast**: añade un nuevo plano (shot) y elige tu iPhone entre las fuentes NDI.
   - **TriCaster**: en la configuración de una entrada, elige tu iPhone entre las fuentes NDI de la red.
3. Aparece la imagen. En el iPhone, la insignia muestra **1 conectado(s)**.

:::note[Captura de pantalla]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
Captura de pantalla próximamente.
:::

## Tally

Cuando tu software envía la información de tally, el iPhone la muestra:

- **Borde rojo** y **Al aire** en la insignia: tu cámara está en directo en la salida de programa.
- **Borde verde**: tu cámara está en previo, lista para entrar.

Así la persona que está delante de la cámara sabe cuándo está al aire. Consulta [Multicámara](/es/ndi-camera/multicam/).

## Consejos

- Cambia el nombre de la cámara en **Ajustes → Nombre del dispositivo** (por ejemplo "Cam 1 – Presentador"). El nuevo nombre es el que muestra tu software.
- Si la imagen se congela o va a tirones, baja la resolución a **720p** o usa un cable. La app muestra un banner rojo **Red saturada** cuando la red no da abasto.
- La imagen sigue la orientación del iPhone en el momento de iniciar el directo. Para enviar siempre en horizontal, configura **Ajustes → Orientación → Siempre horizontal**.

:::tip[¿Sin NDI? Usa el enlace de navegador]
vMix también puede mostrar una página web como entrada (**Web Browser**). Usa el enlace `http://IP:8080` de la app, igual que con la [fuente de navegador de OBS](/es/ndi-camera/obs/). Pierdes el tally, pero necesitas mucho menos ancho de banda.
:::

Si tu iPhone no aparece en la lista, consulta [Cámara no encontrada](/es/ndi-camera/troubleshooting/#cámara-no-encontrada-en-obs-vmix-o-zoom).
