---
title: Solución de problemas
description: Fuente NDI® no visible en OBS o vMix, retardo y calidad de imagen, sin sonido, imagen negra, marca de agua que sigue tras comprar Pro.
---

## La fuente NDI no aparece

Tu móvil no está en la lista de fuentes NDI® de OBS, vMix o Wirecast. Comprueba estos puntos en orden.

1. **¿Has empezado a compartir?** La fuente solo existe mientras la app está emitiendo: la app muestra **EN DIRECTO** (iPhone/iPad) o el contador de tiempo de la emisión (Android).
2. **¿Misma red?** El móvil y el ordenador deben estar en la **misma red Wi-Fi** y la misma subred. No uno en la Wi-Fi principal y el otro en una red de invitados, ni el móvil con datos móviles. Un ordenador conectado por cable al **mismo router** vale.
3. **¿Wi-Fi de invitados, de hotel, de oficina o de un centro educativo?** Estas redes suelen usar **aislamiento de clientes** (o "aislamiento AP"): los dispositivos no se ven entre sí. Usa otra red, tu propio router, o desactiva el aislamiento en los ajustes del router.
4. **¿Red local permitida? (iPhone y iPad)** Abre en iOS **Ajustes → Privacidad y seguridad → Red local** y activa **ScreenShare**. Sin esto, el ordenador no puede ver el iPhone.
5. **¿Firewall en el ordenador?**
   - **Windows**: permite OBS, vMix o NDI Tools en **redes privadas** cuando Windows lo pregunte, y configura tu conexión Wi-Fi o Ethernet como red **Privada**, no Pública. Los firewalls de antivirus de terceros también pueden bloquear NDI.
   - **Mac**: en **Ajustes del Sistema → Red → Firewall**, permite las conexiones entrantes para OBS. En **Ajustes del Sistema → Privacidad y seguridad → Red local**, permite OBS.
6. **¿VPN?** Desactiva cualquier VPN en el ordenador y en el móvil: puede ocultar la red local.
7. **OBS: ¿está instalado DistroAV con el NDI Runtime?** Sin ellos, no hay **NDI™ Source** en OBS. Consulta [OBS Studio](/es/ndi-screenshare/obs/).
8. **Reinicia**: detén y vuelve a iniciar la emisión en la app, y reinicia OBS o vMix.

### Detección bloqueada en la red (mDNS / Bonjour)

NDI encuentra las fuentes automáticamente con **mDNS** (Bonjour), un protocolo multicast. Algunos routers, sistemas mesh o redes gestionadas bloquean el multicast, así que la fuente nunca aparece aunque la red funcione.

- En los ajustes del router, busca opciones como **multicast**, **IGMP snooping** o **mDNS / Bonjour** y actívalas.
- **Añade a mano la dirección IP del móvil.** Busca la dirección IP del móvil (Android: está al principio del enlace del Web Viewer; iPhone: **Ajustes → Wi-Fi → ⓘ** junto a tu red). Después:
  - con **NDI Access Manager** (incluido en las NDI Tools gratuitas), abre **Remote Sources** y añade la dirección IP del móvil;
  - en OBS con DistroAV, añade la dirección IP en el ajuste **extra IPs** del plugin (ajustes de DistroAV en el menú **Herramientas**) y reinicia OBS.
- **Android, prueba rápida**: abre el enlace del [Web Viewer](/es/ndi-screenshare/web-viewer/) en el ordenador. Si aparece la imagen, la red funciona y el problema es la detección NDI o el firewall.

## Retardo, tirones o mala calidad

NDI envía vídeo de alta calidad y necesita una red rápida y estable.

- Usa **Wi-Fi de 5 GHz** (o Wi-Fi 6), cerca del router. Evita las redes de 2,4 GHz saturadas.
- **Conecta el ordenador al router** con un cable: así solo el móvil usa la Wi-Fi.
- Evita otro tráfico intenso al mismo tiempo (descargas, copias de seguridad en la nube, videollamadas en la misma Wi-Fi).
- Mantén el móvil **enchufado** y que no se caliente demasiado: un móvil caliente reduce su rendimiento.
- **Fotos** y **PDF** envían una imagen fija en 1080p: necesitan mucho menos ancho de banda que la pantalla o la cámara.
- En Android, el [Web Viewer](/es/ndi-screenshare/web-viewer/) es más ligero que NDI en una red débil.
- En el software del ordenador, muestra la fuente a su tamaño real: estirar a pantalla completa la pantalla de un móvil en vertical hace que se vea borrosa.

## Sin sonido

**Pantalla en iPhone y iPad**

- El sonido de tus apps se envía automáticamente. Para tu **voz**, activa el **micrófono** en el menú de transmisión de iOS (toca **Iniciar** y luego el botón del micrófono) antes de **Iniciar transmisión**.
- Comprueba el volumen de la app que compartes y que el modo silencio no la está silenciando.

**Pantalla en Android**

- Android necesita el permiso de micrófono para capturar el sonido de tus apps. Si elegiste **Continue without sound**, permite el micrófono para NDI ScreenShare en **Ajustes → Aplicaciones → NDI ScreenShare → Permisos** de Android y vuelve a iniciar la emisión.
- Algunas apps no permiten capturar su sonido: aparecen en silencio en la emisión.

**Cámara**

- Comprueba que está seleccionado **Sonido activado**. Si la app muestra **Activar sonido** o **Sin sonido: el micrófono no está permitido.**, tócalo o permite el micrófono en los ajustes del móvil.

**Fotos y PDF** no envían ningún sonido.

**En tu software**

- OBS: comprueba que la fuente no está silenciada en el **Mezclador de audio**. Con el Web Viewer, marca **Controlar audio mediante OBS** en la fuente Navegador.
- vMix: comprueba que el audio de la entrada está activado.

## Imagen negra

- **Las apps que protegen sus vídeos** (la mayoría de servicios de streaming) envían una imagen negra: es su protección anticopia, no un error.
- **iPhone y iPad**: si no se seleccionó ScreenShare en el menú de transmisión de iOS, no se envía nada. Toca **Iniciar**, elige **ScreenShare** y luego **Iniciar transmisión**.
- **Android**: algunas apps ocultan su contenido a la captura de pantalla (apps bancarias, vídeos protegidos).

## Las notificaciones aparecen en la emisión

Cuando compartes la pantalla, se envía todo lo que hay en ella, notificaciones incluidas. Activa **No molestar** (o un modo de concentración) antes de entrar en directo.

## La marca de agua sigue ahí después de comprar Pro

1. Asegúrate de haber iniciado sesión con la misma **cuenta de Apple** (iPhone/iPad) o **cuenta de Google** (Android) que usaste para la compra.
2. Restaura tu compra:
   - **iPhone y iPad**: toca el icono del engranaje (**Ajustes y ayuda**) y luego **Restaurar compras**. Deberías ver **Se ha restaurado tu compra.**
   - **Android**: abre **Settings** (ajustes) en la barra inferior y luego **Purchases → Restore purchases**. Deberías ver **Your Pro purchase has been restored.**
3. Detén la emisión y vuelve a iniciarla.

Si la app indica que no se ha encontrado ninguna compra, revisa la cuenta y que tu suscripción siga activa. Consulta [ScreenShare Pro](/es/ndi-screenshare/pro/).
