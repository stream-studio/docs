---
title: Stream Studio NDI Camera
description: Transformez votre iPhone en caméra live pour OBS, vMix, Zoom et bien plus, via NDI®, un lien navigateur ou RTSP.
sidebar:
  label: Présentation
---

**Stream Studio NDI Camera** transforme votre iPhone en caméra live sans fil. Votre ordinateur reçoit l'image via votre réseau local, sans câble ni carte d'acquisition. Utilisez-la dans OBS Studio, vMix, Wirecast, TriCaster, Zoom, Teams, Meet, VLC, ou tout simplement dans un navigateur web.

:::note[Capture d'écran]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
Capture d'écran à venir.
:::

## Trois façons de recevoir l'image

L'app envoie l'image de trois façons **en même temps**. Choisissez celle qui convient à votre logiciel.

| | Lien navigateur (WebRTC) | NDI® | RTSP |
|---|---|---|---|
| **Adresse** | `http://IP:8080` | Affiché par son nom, par ex. « Stream Studio Cam A1B » | `rtsp://IP:8554/preview` |
| **À installer sur l'ordinateur** | Rien | Intégré à vMix, Wirecast, TriCaster. OBS demande le plugin DistroAV + le NDI Runtime. Zoom/Teams/Meet demandent les NDI Tools. | Rien (VLC ou votre encodeur) |
| **Délai (latence)** | Faible | Le plus faible | Plus élevé (selon le lecteur) |
| **Tally** | Non | Oui (bordure rouge / verte) | Non |
| **Débit réseau nécessaire** | Quelques Mbit/s | Environ 45 Mbit/s (720p), 100 Mbit/s (1080p), 400 Mbit/s (4K) par récepteur | Quelques Mbit/s |
| **Idéal pour** | OBS, n'importe quel navigateur, installations rapides | Productions multicam, vMix, TriCaster | VLC, encodeurs matériels, enregistreurs |

:::tip[Vous hésitez ? Commencez par le lien navigateur]
Il fonctionne partout, sans rien installer, et demande peu de débit. Vous pourrez passer à NDI plus tard.
:::

## Ce qu'il vous faut

- Un iPhone avec **Stream Studio NDI Camera** installé.
- Un ordinateur (ou une tablette, ou un boîtier TV) sur le **même réseau** que l'iPhone :
  - le même réseau Wi-Fi (le 5 GHz est préférable), **ou**
  - un **adaptateur Ethernet USB-C** branché sur l'iPhone et un câble vers votre box. C'est l'option la plus fiable.
- Quand l'app le demande, autorisez **Caméra**, **Réseau local** et (si vous le souhaitez) **Micro (facultatif)**. Sans l'autorisation réseau local, votre ordinateur ne peut pas trouver l'iPhone.

## Démarrage rapide en 2 minutes

1. Ouvrez l'app. La première fois, indiquez **où vous voulez voir votre iPhone** (OBS Studio ; vMix, Wirecast, TriCaster ; Zoom, Teams, Meet ; ou VLC ou un autre lecteur RTSP) et acceptez les autorisations.
2. Connectez l'iPhone et l'ordinateur au même réseau Wi-Fi.
3. Touchez le gros bouton **Live** en bas de l'écran. Le badge en haut affiche **LIVE** et le nom de votre caméra.
4. Une carte **Connectez votre logiciel** apparaît avec les étapes exactes et le lien pour le logiciel choisi. Suivez-la :
   - **OBS** : ajoutez une source Navigateur avec le lien `http://IP:8080`. Voir [OBS Studio](/fr/ndi-camera/obs/).
   - **vMix, Wirecast, TriCaster** : ajoutez une entrée NDI. Voir [vMix, Wirecast, TriCaster](/fr/ndi-camera/vmix-wirecast-tricaster/).
   - **Zoom, Teams, Meet** : utilisez NDI Webcam. Voir [Zoom, Teams, Meet](/fr/ndi-camera/zoom-teams-meet/).
   - **VLC** : ouvrez le lien RTSP. Voir [RTSP et VLC](/fr/ndi-camera/rtsp-vlc/).
5. Dès que votre logiciel se connecte, le badge affiche **1 connecté(s)**. Vous êtes en direct !

:::tip
Touchez l'icône de partage à côté d'un lien pour l'envoyer sur votre ordinateur (AirDrop, Messages, e-mail…). C'est plus rapide que de taper une adresse IP.
:::

## Retrouver vos liens plus tard

Les liens sont toujours dans **Réglages → Pages navigateur** :

- **Aperçu OBS / navigateur** : `http://IP:8080`
- **Télécommande** : `http://IP:8080/control`

`IP` est l'adresse de votre iPhone sur le réseau local, par exemple `192.168.1.42`. L'app la remplit pour vous.

## L'écran principal en un coup d'œil

- **En haut à gauche** : l'état. **Prêt · « nom »** avant le live ; **LIVE · nom**, le nombre de récepteurs et la pastille réseau pendant le live.
- **En haut à droite** : le bouton **?** ouvre cette aide.
- **Barre du bas** : couper le micro, grille, lampe · bouton **Live** · zoom −, zoom +, changer de caméra.
- **Pastilles de panneaux** juste au-dessus : **Caméra**, **Audio**, **Exposition**, **Zoom**, **Mise au point**, **Look**, **Aides**, **Prompteur** et **Réglages**.

## Pour aller plus loin

- [Réglages de la caméra](/fr/ndi-camera/camera-settings/) : résolution, images par seconde, exposition, mise au point.
- [Télécommande](/fr/ndi-camera/remote-control/) : contrôlez l'iPhone depuis une tablette ou un autre téléphone.
- [Réseau](/fr/ndi-camera/network/) : obtenez une image fluide, sans images perdues.
- [Dépannage](/fr/ndi-camera/troubleshooting/) : caméra introuvable, image noire, scintillement…
