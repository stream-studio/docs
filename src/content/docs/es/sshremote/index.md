---
title: SSH & Telnet Remote
description: "Soporte de SSH & Telnet Remote en iPhone, iPad y Mac: qué hace la app, gratis o Pro, restaurar compras y preguntas frecuentes."
---

**SSH & Telnet Remote** es un cliente SSH y Telnet para iPhone, iPad y Mac, publicado por Stream Studio.

## Qué hace la app

- Conectarte a tus servidores por **SSH** con contraseña, clave (ed25519, ECDSA, RSA, Secure Enclave, claves protegidas con frase de contraseña) o verificación en dos pasos (keyboard-interactive).
- Verificar las claves de host de los servidores y avisarte si una clave cambia.
- Conectarte a equipos antiguos por **Telnet**.
- Trabajar en varias sesiones a la vez con pestañas y vista dividida, una fila de teclas extra, snippets y redirección de puertos.
- Explorar y transferir archivos por **SFTP**.
- Bloquear la app con Face ID o Touch ID y, si quieres, sincronizar tus hosts y snippets con iCloud.

:::caution[Telnet no está cifrado]
Telnet envía todo, contraseñas incluidas, en texto claro por la red. Úsalo solo en redes de confianza y prefiere SSH siempre que el equipo lo admita.
:::

## Gratis o Pro

La app es gratuita para descargar y usar. La versión gratuita incluye:

- hasta **2 hosts guardados**;
- **1 clave ed25519 generada**;
- sesiones SSH y Telnet con el tema predeterminado.

**Pro** (suscripción o compra única, a través del App Store) desbloquea:

- hosts ilimitados;
- gestión completa de claves: varias claves, importación de claves, otros tipos de clave y claves en Secure Enclave;
- redirección de puertos, snippets, temas, vista dividida y SFTP.

## Restaurar tus compras

Si ya compraste Pro (por ejemplo en un dispositivo nuevo o tras reinstalar), abre **Ajustes › Acerca de › Restaurar compras**, o toca **Restaurar** en la pantalla Pro. Usa la misma cuenta de Apple con la que compraste.

Para cambiar o cancelar una suscripción, ve a las suscripciones de tu cuenta de Apple (en iPhone: **Ajustes › tu nombre › Suscripciones**).

## Preguntas frecuentes

### ¿Se envían mis claves privadas a algún sitio?

No. Las claves privadas se crean o importan en tu dispositivo y se guardan solo en su **llavero** (Keychain), opcionalmente en la Secure Enclave. Nunca se envían a Stream Studio y nunca se sincronizan, ni siquiera con iCloud.

### ¿Dónde se guardan mis contraseñas?

Las contraseñas de los servidores se guardan en el **llavero** de tu dispositivo. Nunca se envían a Stream Studio y no se sincronizan.

### ¿Es obligatorio iCloud?

No. La sincronización con iCloud es **opcional y está desactivada por defecto**. Si activas **Ajustes › Sincronizar hosts y snippets con iCloud**, tus hosts y snippets se sincronizan mediante tu cuenta privada de iCloud. Las claves y contraseñas se quedan en cada dispositivo: en otro dispositivo, los hosts que usan una clave piden una contraseña hasta que añadas una clave allí.

### ¿Ve Stream Studio mis servidores o comandos?

No. Las conexiones van directamente de tu dispositivo a los servidores que añades. Consulta la [política de privacidad](/es/sshremote/privacy/).

## Contacto

Preguntas, errores o sugerencias: [contáctanos](https://stream.studio/contact-us/).
