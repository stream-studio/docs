---
title: RTSP et VLC
description: Regardez ou enregistrez votre iPhone avec VLC, ffplay ou un encodeur matériel grâce au lien RTSP.
---

RTSP est un lien vidéo standard compris par de nombreux lecteurs, encodeurs et enregistreurs. Stream Studio NDI Camera le propose en plus de NDI® et du lien navigateur, **sans rien à installer**.

## Votre lien RTSP

```
rtsp://IP:8554/preview
```

`IP` est l'adresse de votre iPhone, par exemple `rtsp://192.168.1.42:8554/preview`. Quand le live est lancé et qu'aucun récepteur n'est encore connecté, la carte **Connectez votre logiciel** affiche le lien complet (si vous avez choisi « VLC ou un autre lecteur RTSP » à la première ouverture de l'app, il s'affiche en grand et vous pouvez le sélectionner pour le copier).

:::note
Le lien RTSP fonctionne **uniquement pendant le live**. Touchez d'abord le bouton **Live**.
:::

## L'ouvrir dans VLC

1. Sur l'iPhone, touchez le bouton **Live**.
2. Dans VLC, choisissez **Média → Ouvrir un flux réseau** (sur Mac : **File → Open Network**).
3. Collez le lien RTSP et cliquez sur **Lire**.

:::note[Capture d'écran]
<!-- SCREENSHOT: VLC "Open Network Stream" dialog with rtsp://IP:8554/preview -->
Capture d'écran à venir.
:::

## L'ouvrir avec ffplay

Si FFmpeg est installé :

```sh
ffplay rtsp://192.168.1.42:8554/preview
```

Pour réduire le délai, vous pouvez limiter la mise en mémoire tampon :

```sh
ffplay -fflags nobuffer -flags low_delay rtsp://192.168.1.42:8554/preview
```

## Encodeurs, enregistreurs et autres logiciels

La plupart des encodeurs matériels, enregistreurs, murs d'images et logiciels NVR/vidéosurveillance acceptent une URL RTSP comme source. Collez le même lien dans leur entrée « RTSP », « caméra IP » ou « flux réseau ».

## Conseils

- RTSP consomme peu de débit (vidéo H.264 compressée, quelques Mbit/s) : il fonctionne bien sur un Wi-Fi ordinaire.
- Les lecteurs mettent le flux RTSP en mémoire tampon : le délai est donc plus élevé qu'avec NDI ou le lien navigateur. Utilisez NDI ou le navigateur si vous avez besoin d'une faible latence.
- Si le lecteur affiche une erreur juste après le lancement du live, attendez quelques secondes et réessayez. Voir [RTSP ne démarre pas](/fr/ndi-camera/troubleshooting/#rtsp--erreur-503-ou-démarrage-lent).
- La résolution suit le réglage de l'app (720p par défaut). Voir [Réglages de la caméra](/fr/ndi-camera/camera-settings/#résolution).
