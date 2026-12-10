---
title: OBS Studio
description: Muestra tu iPhone en OBS Studio con una fuente Navegador (recomendado, nada que instalar) o con NDI®.
---

Hay dos formas de llevar tu iPhone a OBS Studio. Te recomendamos la **fuente Navegador**: no hay nada que instalar y funciona en cualquier red. Si necesitas el menor retardo o el tally, usa [NDI®](#prefieres-ndi).

## Recomendado: fuente Navegador

### Antes de empezar

- El iPhone y el ordenador están en la **misma red Wi-Fi** (o el iPhone usa un adaptador Ethernet USB-C).
- Stream Studio NDI Camera está **abierta** en el iPhone.

### Pasos

1. En el iPhone, toca **En directo**. La tarjeta **Conecta tu software** muestra tu enlace, por ejemplo `http://192.168.1.42:8080`.
   También lo encuentras en cualquier momento en **Ajustes → Páginas del navegador → Vista previa OBS / navegador**.
2. En OBS, en **Fuentes**, haz clic en **+** y elige **Navegador**. Ponle un nombre (por ejemplo "iPhone") y haz clic en **Aceptar**.
3. En **URL**, pega el enlace de la app.
4. Ajusta **Ancho** y **Alto** según la resolución elegida en la app:

   | Resolución en la app | Ancho | Alto |
   |---|---|---|
   | 720p (por defecto) | 1280 | 720 |
   | 1080p | 1920 | 1080 |
   | 4K | 3840 | 2160 |

   La tarjeta de la app muestra los valores exactos para tu resolución actual. Si grabas en **vertical**, intercambia ancho y alto (por ejemplo 720 × 1280).
5. Marca **Controlar audio mediante OBS** para tener el sonido del iPhone en OBS.
6. Haz clic en **Aceptar**. Aparece la imagen.

:::note[Captura de pantalla]
<!-- SCREENSHOT: OBS Browser source properties with URL http://IP:8080, width 1280, height 720 and "Control audio via OBS" ticked -->
Captura de pantalla próximamente.
:::

:::tip[La imagen aparece sola]
Puedes añadir la fuente Navegador **antes** de iniciar el directo. OBS muestra negro hasta que tocas **En directo** y luego la imagen aparece automáticamente. Si detienes y reinicias el directo, vuelve sola. No hace falta actualizar.
:::

Dentro de OBS, la página **no muestra ningún texto** sobre tu imagen (ningún mensaje "Connecting…"): solo ves negro mientras espera y después tu cámara.

:::tip[Envía el enlace a tu ordenador]
Junto al enlace en la app, toca el icono de copiar, o el de compartir para enviarlo por AirDrop, Mensajes o correo.
:::

### Bueno saberlo

- El enlace no cambia mientras tu iPhone mantenga la misma dirección en la red. Si la dirección cambia (nueva Wi-Fi, reinicio del router), actualiza la URL en las propiedades de la fuente.
- Mantén la app **abierta y en primer plano** en el iPhone.
- Si falta el sonido, comprueba que **Controlar audio mediante OBS** está marcado y que la fuente no está silenciada en el **Mezclador de audio**. Consulta [Audio](/es/ndi-camera/audio/).

## ¿Prefieres NDI®?

NDI es un estándar profesional de vídeo por red. En OBS requiere un poco más de configuración.

**Ventajas**

- El **menor retardo**.
- El **tally**: un borde rojo en el iPhone cuando tu cámara está al aire y verde cuando está en previo. Muy útil en multicámara.
- Ideal para montajes [multicámara](/es/ndi-camera/multicam/).

**Inconvenientes**

- Dos instalaciones gratuitas en el ordenador: el plugin **DistroAV** y el **NDI Runtime**.
- Una **red rápida**: unos 45 Mbit/s en 720p, 100 Mbit/s en 1080p y 400 Mbit/s en 4K. Usa Wi-Fi de 5 GHz o, mejor aún, un cable. Consulta [Red](/es/ndi-camera/network/).

### Pasos

1. En el ordenador, instala el plugin **DistroAV** para OBS y el **NDI Runtime** siguiendo la [guía de instalación de DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation). Reinicia OBS.
   En la app, la sección **¿Prefieres NDI®?** de la tarjeta de ayuda tiene un botón **Enviar el enlace de instalación de DistroAV a mi ordenador**.
2. En el iPhone, toca **En directo**.
3. En OBS, en **Fuentes**, haz clic en **+** y elige **NDI™ Source**.
4. En **Source name**, selecciona tu iPhone, por ejemplo « Stream Studio Cam A1B ». Haz clic en **Aceptar**.

:::note[Captura de pantalla]
<!-- SCREENSHOT: OBS NDI Source properties with the iPhone selected in "Source name" -->
Captura de pantalla próximamente.
:::

:::tip
El nombre que aparece en OBS es el **Nombre del dispositivo** de **Ajustes**. Ponle un nombre claro como "iPhone – Plano general", sobre todo si usas varios iPhone.
:::

Si el iPhone no aparece en la lista, consulta [Cámara no encontrada](/es/ndi-camera/troubleshooting/#cámara-no-encontrada-en-obs-vmix-o-zoom).
