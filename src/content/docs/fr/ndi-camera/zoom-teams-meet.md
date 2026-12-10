---
title: Zoom, Teams, Meet
description: Utilisez votre iPhone comme webcam dans Zoom, Microsoft Teams ou Google Meet avec les NDI® Tools gratuits.
---

Les apps de visioconférence n'acceptent que des webcams. Pour transformer le flux NDI® de votre iPhone en webcam, installez les **NDI Tools** gratuits sur votre ordinateur. Ils comprennent **NDI Webcam** (appelé **NDI Virtual Input** dans les anciennes versions), qui crée une caméra virtuelle.

## 1. Installez les NDI Tools (une seule fois)

1. Sur votre ordinateur, téléchargez les **NDI Tools** gratuits sur [ndi.video/tools](https://ndi.video/tools/). Ils existent pour Windows et Mac.
2. Installez-les et redémarrez l'ordinateur si on vous le demande.

:::tip
Dans l'app, la carte **Connectez votre logiciel** propose un bouton **M'envoyer le lien d'installation** : il envoie le lien de téléchargement des NDI Tools sur votre ordinateur.
:::

## 2. Connectez l'iPhone

1. Mettez l'iPhone et l'ordinateur sur le **même réseau Wi-Fi** (le 5 GHz est préférable).
2. Sur l'iPhone, touchez le bouton **Live**.
3. Sur l'ordinateur, ouvrez **NDI Webcam** et sélectionnez votre iPhone, par exemple « Stream Studio Cam A1B ».
4. Dans Zoom, Teams ou Meet, ouvrez les réglages vidéo et choisissez **NDI Webcam** comme caméra.

:::note[Capture d'écran]
<!-- SCREENSHOT: NDI Webcam source selection with the iPhone, and Zoom video settings with "NDI Webcam" selected -->
Capture d'écran à venir.
:::

## Son

Vous pouvez continuer à utiliser le micro de votre ordinateur pendant l'appel, ou utiliser celui de l'iPhone. Si vous utilisez le son de l'iPhone, choisissez le périphérique audio NDI correspondant dans les réglages audio de l'app de visioconférence. Voir [Audio](/fr/ndi-camera/audio/).

## Conseils

- **Miroir** : les apps de visioconférence affichent souvent votre propre aperçu en miroir. Les autres participants vous voient dans le bon sens. Le réglage **Inverser la caméra avant dans le flux (miroir)** de l'app est décrit dans [Réglages de la caméra](/fr/ndi-camera/camera-settings/#miroir).
- **Soignez votre image** : essayez le panneau **Look** (chaleur, lissage de la peau). Voir [Looks et LUT](/fr/ndi-camera/looks-and-luts/).
- **Évitez la surchauffe** : les longs appels peuvent faire chauffer l'iPhone. Branchez-le et retirez la coque. Voir [Dépannage](/fr/ndi-camera/troubleshooting/#liphone-chauffe-ou-la-batterie-se-vide).

:::tip[Vous utilisez déjà OBS ?]
Vous pouvez aussi ajouter l'iPhone dans OBS avec une [source Navigateur](/fr/ndi-camera/obs/), puis cliquer sur **Démarrer la caméra virtuelle** dans OBS et choisir **OBS Virtual Camera** dans votre appel. Pas besoin des NDI Tools.
:::
