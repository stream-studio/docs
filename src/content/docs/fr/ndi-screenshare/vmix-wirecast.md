---
title: vMix et Wirecast
description: Ajoutez votre téléphone comme entrée NDI® dans vMix ou Wirecast. Rien à installer sur l'ordinateur.
---

vMix et Wirecast reçoivent le NDI® d'origine : **rien à installer** sur l'ordinateur. Votre téléphone apparaît comme une source NDI sur le réseau.

:::tip[Tuto pas à pas]
Captures, animations et dépannage : [Tuto : partager l'écran du téléphone dans vMix](/fr/ndi-screenshare/tutorial-vmix/).
:::

## Avant de commencer

- Le téléphone et l'ordinateur sont sur le **même réseau** (même Wi-Fi ; l'ordinateur peut être relié par câble à la même box ou au même routeur).
- Le partage est lancé dans l'app :
  - **iPhone et iPad** : **Démarrer**, puis **Démarrer la diffusion** dans le menu d'iOS (Écran), ou **Lancer la caméra**, **Lancer les photos**, **Lancer le PDF**.
  - **Android** : **Démarrer la diffusion**.

## vMix

1. Cliquez sur **Add Input** (en bas à gauche), puis choisissez **NDI** (dans la liste, ou dans l'onglet **NDI / Desktop Capture** selon votre version).
2. Sélectionnez votre téléphone :
   - iPhone et iPad : « VOTRE-APPAREIL (Screenshare) »
   - Android : « VOTRE-APPAREIL (Android Screen) »
3. Cliquez sur **OK**. L'entrée apparaît, avec l'image et le son.

## Wirecast

1. Cliquez sur **+** sur un calque pour ajouter un plan, puis choisissez le type de source **NDI**.
2. Sélectionnez votre téléphone dans la liste des sources NDI du réseau (mêmes noms que ci-dessus).
3. Le plan affiche l'image de votre téléphone.

## Autres apps NDI

Toute app qui reçoit le NDI fonctionne de la même façon : par exemple **NDI Studio Monitor** (gratuit, dans les NDI Tools) pour vérifier l'image sur l'ordinateur, ou un **TriCaster**. Cherchez le même nom de source.

:::tip[Une seule source pour tout]
La source NDI reste la même quoi que vous partagiez : passez d'**Écran** à **PDF** ou **Caméra** dans l'app, et vMix ou Wirecast gardent la même entrée.
:::

## Astuces

- Utilisez un Wi-Fi 5 GHz, ou un réseau filaire sur l'ordinateur, pour une image plus fluide.
- Activez **Ne pas déranger** sur le téléphone pour que les notifications n'apparaissent pas dans votre stream.
- Aucune source NDI dans la liste ? Voir [Dépannage](/fr/ndi-screenshare/troubleshooting/).
- Android sans NDI : vMix sait afficher une page web comme entrée (**Web Browser**). Utilisez le lien du [Web Viewer](/fr/ndi-screenshare/web-viewer/).
