---
title: Audio
description: Choisissez le micro, utilisez des AirPods ou un micro filaire, coupez le son et récupérez-le dans OBS.
---

Stream Studio NDI Camera peut envoyer le son avec la vidéo. Le micro est **facultatif** : si vous avez refusé l'accès au micro, vous pouvez quand même faire un live en vidéo seule.

## Choisir le micro

1. Touchez la pastille **Audio**.
2. Ouvrez le menu **Microphone** et choisissez :
   - **Automatique** : iOS choisit l'entrée (par exemple vos AirPods dès qu'ils sont connectés). Le nom du micro utilisé s'affiche en dessous.
   - **iPhone · micro avant**, **iPhone · micro arrière** ou **iPhone · micro du bas** : l'un des micros intégrés de l'iPhone. Prenez celui qui est tourné vers la personne qui parle.
   - **Casque filaire**, un micro ou une interface audio USB-C, ou vos **AirPods** (affichés par leur nom).
3. Vous venez de brancher un nouveau micro ? Touchez **Refresh** pour mettre la liste à jour.

Si le micro choisi est déconnecté (AirPods rangés dans leur boîtier…), l'app repasse en **Automatique**.

Le vumètre à droite de l'écran vous montre que le son arrive bien.

:::note[Capture d'écran]
<!-- SCREENSHOT: the Audio panel with the Microphone menu open (Automatic, iPhone · front mic, AirPods…) -->
Capture d'écran à venir.
:::

## AirPods et micros Bluetooth

Les AirPods et autres casques Bluetooth servent de micros sans fil, pratique quand la personne qui parle est à quelques mètres de l'iPhone.

- Connectez-les à l'iPhone comme d'habitude, puis choisissez-les dans le menu **Microphone** (ou laissez **Automatique**).
- Les micros Bluetooth ont une qualité de son inférieure à celle des micros intégrés de l'iPhone ou d'un micro filaire, et ajoutent un léger décalage. Pour le meilleur son, utilisez un micro filaire USB-C ou Lightning.

## Couper le son

Touchez le **bouton micro** en bas à gauche. Quand il est rouge et barré, le son est coupé. Vous pouvez aussi couper le son depuis la [télécommande](/fr/ndi-camera/remote-control/) avec le bouton **Mic**.

## Le son dans OBS

- **Source Navigateur** : cochez **Contrôler l'audio via OBS** dans les propriétés de la source. Le son apparaît alors dans le **Mixeur audio** d'OBS. Sans cette option, OBS ne capte pas le son.
- **Source NDI®** : le son arrive automatiquement avec l'image.

:::tip[Son décalé ?]
Si le son est en avance ou en retard sur l'image, ouvrez les **Propriétés audio avancées** dans OBS (clic droit sur la source dans le Mixeur audio) et ajustez le **Décalage de synchronisation**.
:::

## Le son dans les autres logiciels

- **vMix, Wirecast, TriCaster** : l'entrée NDI inclut le son.
- **Zoom, Teams, Meet** : voir [Zoom, Teams, Meet](/fr/ndi-camera/zoom-teams-meet/#son).
- **Page navigateur** : si le navigateur bloque la lecture automatique avec le son, cliquez sur **▶ Play**.

Toujours pas de son ? Voir [Dépannage](/fr/ndi-camera/troubleshooting/#pas-de-son).
