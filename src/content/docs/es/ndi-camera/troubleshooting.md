---
title: Solución de problemas
description: Soluciones a los problemas más comunes. Cámara no encontrada, imagen negra, parpadeo, calor, errores RTSP y sonido.
---

## Cámara no encontrada en OBS, vMix o Zoom

Tu iPhone no aparece en la lista de fuentes NDI®, o el enlace de navegador no carga.

1. **¿Está activo el directo?** Toca **En directo** en el iPhone. NDI y RTSP solo funcionan durante el directo.
2. **¿Está permitido el acceso a la red local?** Si la app muestra **Red local bloqueada: tu ordenador no ve este iPhone. Abrir Ajustes**, tócalo y activa **Red local** para la app en los Ajustes de iOS.
3. **¿La misma red?** El iPhone y el ordenador deben estar en la **misma red Wi-Fi** (no uno en la red de 2,4 GHz y el otro en una red de invitados aparte, ni con datos móviles).
4. **¿Wi-Fi de invitados o pública?** Las redes de hoteles, oficinas, centros educativos e invitados suelen usar **aislamiento de clientes**: los dispositivos no se ven entre sí. Usa otra red, un router propio o Compartir Internet del iPhone.
5. **¿VPN?** Desactiva cualquier VPN en el ordenador y en el iPhone. Una VPN puede ocultar la red local.
6. **¿Firewall?** En Windows, permite OBS, vMix o NDI Tools en **redes privadas** cuando Windows lo pregunte. Asegúrate de que tu Wi-Fi está configurada como red **Privada**, no Pública. En Mac, revisa **Ajustes del Sistema → Red → Firewall** y permite el acceso a la **Red local** para OBS en **Privacidad y seguridad**.
7. **Prueba el enlace de navegador**: abre `http://IP:8080` en el ordenador. Si funciona, la red está bien y el problema está en NDI (plugin, NDI Runtime o firewall). Si no funciona, el ordenador no llega al iPhone en absoluto.
8. **Reinicia**: cierra y vuelve a abrir la app, y reinicia OBS / vMix después de instalar las herramientas NDI.

:::tip
En OBS con NDI, comprueba también que tanto **DistroAV** como el **NDI Runtime** están instalados. Consulta [OBS Studio](/es/ndi-camera/obs/#prefieres-ndi).
:::

## Imagen negra en la fuente de navegador de OBS

- **El directo no ha empezado.** La fuente se queda en negro hasta que tocas **En directo**; luego la imagen aparece sola.
- **Enlace incorrecto.** Revisa la URL en las propiedades de la fuente. Debe coincidir exactamente con **Ajustes → Páginas del navegador → Vista previa OBS / navegador**. La dirección IP puede cambiar si el iPhone se vuelve a conectar a la Wi-Fi.
- **La app está en segundo plano.** Mantén Stream Studio NDI Camera abierta en el iPhone.
- **Actualiza la fuente.** En las propiedades de la fuente, haz clic en **Actualizar la caché de la página actual**, o abre el enlace en un navegador normal para ver el mensaje de estado (**Waiting for the live to start…**, **Camera offline · reconnecting…**).

## La imagen parpadea

El parpadeo o las bandas que se desplazan vienen de luces alimentadas a 50 o 60 Hz.

- Ajusta los **fotogramas por segundo** a tu red eléctrica: **25 o 50 fps** en países de 50 Hz (Europa…), **30 o 60 fps** en países de 60 Hz (Norteamérica…).
- Con la exposición en **Manual**, usa una velocidad de obturación de **1/50 o 1/100** (50 Hz) o **1/60 o 1/120** (60 Hz).

Consulta [Ajustes de la cámara](/es/ndi-camera/camera-settings/#fotogramas-por-segundo-y-parpadeo).

## La imagen se congela o pierde fotogramas

- Mira el indicador de red. Naranja o rojo significa que la red no da abasto.
- Baja la resolución a **720p**, usa **Wi-Fi de 5 GHz** o un **adaptador Ethernet USB-C**.
- Plantéate usar el [enlace de navegador](/es/ndi-camera/obs/) en lugar de NDI: necesita mucho menos ancho de banda.

Consulta [Red](/es/ndi-camera/network/).

## El iPhone se calienta o la batería se agota

Emitir vídeo es exigente. Cuando el iPhone se calienta demasiado, la app muestra **Tu iPhone se está calentando: quita la funda, baja el brillo o colócalo en un lugar más fresco.** Por debajo del 20 % de batería (si no se está cargando), muestra **Batería … %: conecta tu iPhone.**

- **Conecta** el iPhone a la corriente en cualquier directo de más de unos minutos.
- **Quita la funda** para que el calor pueda salir.
- Mantenlo lejos de la luz directa del sol y de los focos que calientan.
- Baja la **resolución** (720p) y los **fotogramas por segundo** (25 o 30 fps).
- Desactiva lo que no necesites: **Vídeo HDR**, **Estabilización**, estilos pesados.
- En la [página de control remoto](/es/ndi-camera/remote-control/), **Temp.** muestra el estado de temperatura (OK, Warm, Hot, Critical).

## Cámara interrumpida

**Cámara interrumpida (llamada u otra app). La emisión se reanuda automáticamente.** iOS ha pausado la cámara, por ejemplo durante una llamada o porque otra app usó la cámara. La emisión vuelve sola después.

:::tip
Activa **No molestar** o **Modo Avión + Wi-Fi** durante los directos importantes para evitar llamadas.
:::

## RTSP: error 503 o inicio lento

- RTSP solo está disponible **mientras el directo está activo**. Inicia primero el directo.
- Justo después de iniciar el directo, el reproductor puede mostrar un error como **503 Service Unavailable** o tardar unos segundos en mostrar la imagen. Espera unos segundos y vuelve a abrir el enlace.
- Revisa el enlace: `rtsp://IP:8554/preview`, con la IP que muestra la app.
- Algunos reproductores almacenan varios segundos en búfer por defecto. Consulta [RTSP y VLC](/es/ndi-camera/rtsp-vlc/) para un comando ffplay de bajo retardo.

## Sin sonido

- Comprueba que el **botón del micrófono** no está en rojo (silenciado).
- Comprueba que la app tiene **acceso al micrófono**: en iOS, **Ajustes → Privacidad y seguridad → Micrófono**.
- En el panel **Audio**, revisa el **Microphone** seleccionado y mira el vúmetro mientras hablas.
- **Fuente de navegador de OBS**: marca **Controlar audio mediante OBS** y comprueba que la fuente no está silenciada en el Mezclador de audio.
- **Navegador**: haz clic en **▶ Play** si aparece.
- **AirPods**: asegúrate de que están conectados al iPhone, no al ordenador.

Consulta [Audio](/es/ndi-camera/audio/).

## ¿Sigues atascado?

Toca **Ajustes → Soporte** en la app para contactarnos. Indícanos tu modelo de iPhone, el software que usas (OBS, vMix…) y si el iPhone va por Wi-Fi o por cable.
