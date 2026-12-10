---
title: Red
description: El indicador de red, cuánto ancho de banda necesita cada modo, consejos de Wi-Fi y uso de un adaptador Ethernet USB-C.
---

Tu imagen viaja por tu red local. Una buena red significa una imagen fluida; una red saturada, fotogramas perdidos y congelaciones.

## El indicador de red

Durante el directo, aparece un **indicador de red** junto a la insignia **LIVE**. Muestra:

- **cómo sale la emisión del iPhone**: **Wi-Fi**, **Cable USB-C** o **Punto de acceso personal**;
- la **velocidad de subida** actual, por ejemplo **Wi-Fi · 42 Mbit/s**.

Su color te indica si la red da abasto con NDI®:

| Color | Significado |
|---|---|
| Gris | Todavía no hay ningún receptor NDI: no hay nada que medir. |
| Verde | **La conexión soporta el flujo.** |
| Naranja | **La conexión es limitada: pueden perderse algunas imágenes.** |
| Rojo | **La conexión está saturada: se pierden imágenes. Baja la resolución o usa un cable.** |

Cuando la red está saturada, aparece un banner rojo: **Red saturada: se pierden imágenes. Cambiar a 720p**. Tócalo para pasar a 720p de un toque.

:::note
El indicador mide el flujo NDI. El navegador y RTSP usan mucho menos ancho de banda y rara vez saturan la red.
:::

## Detalles de la red

Toca el indicador para abrir la hoja **Red**:

- **El flujo pasa por**: Wi-Fi, Cable USB-C o Punto de acceso personal.
- **Enviado**: lo que el iPhone está enviando realmente.
- **Necesario para NDI®**: lo que NDI debería enviar. Si **Enviado** está muy por debajo de **Necesario**, la red no da abasto.
- **Espectadores en navegador (WebRTC)**: número de **Espectadores**, **Latencia**, **Pérdida de paquetes** y **Jitter** de las personas que miran en un navegador o en una fuente de navegador de OBS.
- **Resolución**: cámbiala aquí mismo, incluso durante el directo.
- **Consejos** para mejorar la conexión.

:::note[Captura de pantalla]
<!-- SCREENSHOT: the Network sheet with "The stream goes through: Wi-Fi", Sent, Needed by NDI and the Resolution picker -->
Captura de pantalla próximamente.
:::

## ¿Cuánto ancho de banda?

| Resolución | NDI® (por receptor) | Navegador / RTSP |
|---|---|---|
| 720p | unos **45 Mbit/s** | unos pocos Mbit/s |
| 1080p | unos **100 Mbit/s** | unos pocos Mbit/s |
| 4K | unos **400 Mbit/s** | unos pocos Mbit/s |

NDI envía una imagen poco comprimida y de muy alta calidad: por eso es rápido y nítido, pero pesado. **Cada receptor NDI** recibe su propia copia: dos ordenadores que reciben el iPhone por NDI necesitan el doble de ancho de banda.

El enlace de navegador y RTSP envían vídeo H.264 comprimido, que solo necesita unos pocos Mbit/s.

## Consejos de Wi-Fi

- Usa **Wi-Fi de 5 GHz** (o Wi-Fi 6/6E) en lugar de 2,4 GHz. En muchos routers, la red de 5 GHz lleva "5G" o "5GHz" en el nombre.
- Quédate **cerca del router**, sin paredes de por medio.
- Conecta el **ordenador al router con un cable**: así solo el iPhone va por Wi-Fi.
- Evita las redes muy cargadas (otras personas emitiendo o descargando).
- Si la imagen se congela, baja la resolución a **720p**.

## La opción más fiable: un adaptador Ethernet USB-C

En los iPhone con puerto USB-C, conecta un **adaptador Ethernet USB-C** y únelo a tu router o switch con un cable. La emisión pasa entonces por el cable: sin cortes de Wi-Fi y con ancho de banda suficiente para 1080p y 4K por NDI.

:::tip
Elige un adaptador con carga pasante (un puerto USB-C para cargar) para poder cargar el iPhone durante los directos largos.
:::

### Cómo saber si NDI pasa por el cable

Inicia el directo y mira el indicador de red: muestra **Cable USB-C**. En la hoja **Red**, **El flujo pasa por** también muestra **Cable USB-C**.

Si sigue indicando **Wi-Fi**, desactiva la Wi-Fi del iPhone (Centro de control) para que todo use el cable. Los enlaces que muestra la app (`http://IP:8080`, RTSP) usarán entonces la dirección del cable.

## Punto de acceso personal

Si no hay Wi-Fi, puedes activar **Compartir Internet** en el iPhone y conectar el ordenador a él. El indicador muestra **Punto de acceso personal**. Va bien para el enlace de navegador o RTSP; NDI en 1080p o 4K puede ser demasiado pesado.
