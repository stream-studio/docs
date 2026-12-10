---
title: Ver en un navegador
description: Mira la cámara de tu iPhone en cualquier navegador web de la misma red y comparte el enlace.
---

Cualquier dispositivo de la misma red puede ver tu iPhone en un navegador web: un ordenador, una tableta, otro teléfono, una smart TV. Sin app ni plugin. Esto también funciona sin NDI®.

## Abrir la página

1. En el iPhone, toca **En directo**.
2. En el otro dispositivo, abre un navegador (Chrome, Safari, Edge, Firefox…) y ve al enlace que muestra la app, por ejemplo:

   ```
   http://192.168.1.42:8080
   ```

   Lo encontrarás en la tarjeta **Conecta tu software** durante el directo y, en cualquier momento, en **Ajustes → Páginas del navegador → Vista previa OBS / navegador**.
3. La imagen aparece a pantalla completa.

:::note[Captura de pantalla]
<!-- SCREENSHOT: the browser page showing the iPhone camera full screen -->
Captura de pantalla próximamente.
:::

## Qué puedes ver en la página

La página se muestra en inglés:

| Mensaje | Significado |
|---|---|
| **Connecting…** | La página está buscando el iPhone. |
| **Waiting for the live to start…** | Se ha encontrado el iPhone, pero el directo aún no ha empezado. La imagen aparece sola cuando tocas **En directo**. |
| **Camera offline · reconnecting…** | La página no puede llegar al iPhone (app cerrada, otra red…). Sigue reintentándolo. |
| Botón **▶ Play** | Tu navegador ha bloqueado la reproducción automática con sonido. Haz clic en **Play**. |

Puedes abrir la página **antes** de iniciar el directo: espera y se conecta automáticamente.

## Compartir el enlace

- En **Ajustes → Páginas del navegador**, toca el icono de compartir junto a **Vista previa OBS / navegador** para enviar el enlace por AirDrop, Mensajes, correo…
- El enlace solo funciona en dispositivos de la **misma red local** que el iPhone. No es un enlace público de internet.
- Varios navegadores pueden verlo a la vez. Cada espectador consume un poco de ancho de banda de subida del iPhone, así que mejor que sean pocos.

:::tip[Comprueba la recepción]
Durante el directo, toca el indicador de red en la parte superior de la pantalla. La sección **Espectadores en navegador (WebRTC)** muestra el número de espectadores, la latencia, la pérdida de paquetes y el jitter.
:::

## Ocultar el texto para una imagen limpia

En OBS la página nunca muestra texto. En otro navegador (por ejemplo, para mostrar la cámara en una TV o un videowall), añade `?clean` al enlace para ocultar los mensajes de estado:

```
http://192.168.1.42:8080/?clean
```

## Relacionado

- Mostrar la página en OBS: [OBS Studio](/es/ndi-camera/obs/).
- Controlar la cámara desde un navegador: [Control remoto](/es/ndi-camera/remote-control/).
