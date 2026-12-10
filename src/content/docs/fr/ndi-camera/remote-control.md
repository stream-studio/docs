---
title: Télécommande
description: Contrôlez la caméra de votre iPhone depuis une tablette, un second téléphone ou un ordinateur grâce à la page /control.
---

Une fois votre iPhone sur son trépied, plus besoin d'y toucher. Ouvrez la **page de télécommande** sur n'importe quel appareil du même réseau et pilotez tout depuis là.

## Ouvrir la télécommande

1. Ouvrez Stream Studio NDI Camera sur l'iPhone (pas besoin que le live soit lancé).
2. Sur une tablette, un autre téléphone ou un ordinateur **du même réseau**, ouvrez le lien affiché dans **Réglages → Pages navigateur → Télécommande**, par exemple :

   ```
   http://192.168.1.42:8080/control
   ```

   Pendant le live, il est aussi affiché dans la carte **Connectez votre logiciel**.

:::note[Capture d'écran]
<!-- SCREENSHOT: the remote control page on a phone, with the preview, ON AIR badge, battery and the controls -->
Capture d'écran à venir.
:::

:::tip[Ajoutez-la à votre écran d'accueil]
Sur un iPad ou un iPhone, ouvrez la page dans Safari, puis touchez **Partager → Sur l'écran d'accueil**. Elle s'ouvre alors comme une app, en plein écran.
:::

## Ce que vous pouvez faire

La page de télécommande est en anglais. Ses libellés sont repris tels quels ci-dessous.

### Live et état

- **Start live / Stop live** : lancer ou arrêter le live. L'arrêt demande une confirmation (**Stop the live?**) pour éviter les erreurs.
- **Badge** à côté du nom de la caméra : **OFF** (arrêté), **LIVE** (en direct), **ON AIR** (à l'antenne, tally rouge), **PREVIEW** (en preview, tally vert) ou **PAUSED** (caméra interrompue, par exemple par un appel).
- Niveau de **Battery** (batterie), avec un ⚡ pendant la charge.
- **NDI** : nombre de récepteurs NDI®. **Browsers** : nombre de spectateurs dans un navigateur.
- **Quality** : la résolution actuelle (720p, 1080p, 4K).
- **Temp.** : l'état thermique de l'iPhone (**OK**, **Warm** = tiède, **Hot** = chaud, **Critical** = critique).

### Aperçu

Un aperçu en direct de la caméra, avec une bordure rouge ou verte selon le tally. Il démarre avec le live (**Live is off · the preview starts with the live**). Décochez **Show preview** en bas de page pour économiser la batterie et le débit.

### Caméra

- **⇄ Camera** : basculer entre les caméras avant et arrière.
- **Torch** : allumer ou éteindre la lampe (si la caméra en a une).
- **Mic** : couper ou réactiver le micro (**Mic on** / **Mic off**).
- **Lens** : choisir l'objectif (grand-angle, ultra grand-angle, téléobjectif… selon votre iPhone).
- Curseur **Zoom**.
- Curseur **Exposure** (luminosité, en mode Auto) et **Exposure mode** : **Auto**, **Lock** (verrou) ou **Manual** (manuel). En manuel, réglez l'**ISO** et la vitesse d'obturation (**Shutter**).
- **Focus** (mise au point) : **Auto**, **Lock** ou **Manual** avec un curseur.
- **White balance** (balance des blancs) : un curseur de température en kelvins (2500 K à 9000 K) et un bouton **Auto**.

### Look

- Préréglages de **Look** : Natural, Vivid, Warm, Cool, Film, B&W, Noir.
- **LUT** : choisir l'une des LUT importées sur l'iPhone, ou **None** (aucune).
- **Skin smoothing** (lissage de la peau).

### Vidéo

- **Frame rate** (images par seconde) : 25, 30, 50 ou 60 fps.
- **Stabilization** : Off, Standard ou Cinematic.
- **HDR**, **Mirror front** (miroir de la caméra avant) et **Center Stage** (cadre centré), si votre iPhone les prend en charge.

Tous ces réglages sont expliqués dans [Réglages de la caméra](/fr/ndi-camera/camera-settings/) et [Looks et LUT](/fr/ndi-camera/looks-and-luts/).

## Conseils

- Utilisez une **tablette ou un second téléphone** comme télécommande : elle tient à côté de votre ordinateur ou dans votre main sur le plateau.
- L'appareil doit être sur le **même réseau** que l'iPhone. Si vous voyez **Camera unreachable · reconnecting…** (caméra injoignable), vérifiez le Wi-Fi et que l'app est bien ouverte sur l'iPhone.
- Plusieurs personnes peuvent ouvrir la télécommande en même temps. Chaque changement s'affiche chez tout le monde.
- Les changements faits sur l'iPhone apparaissent aussi sur la page de télécommande.
- Gardez l'app au premier plan sur l'iPhone. Si elle passe en arrière-plan alors que le live est arrêté, la page se déconnecte jusqu'à ce que vous rouvriez l'app.
