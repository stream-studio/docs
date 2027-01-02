---
title: vMix, Wirecast, TriCaster
description: Ajoutez votre iPhone comme entrée NDI® dans vMix, Wirecast ou TriCaster.
---

vMix, Wirecast et TriCaster prennent en charge NDI® nativement : **rien à installer**. Votre iPhone apparaît comme une source NDI sur le réseau.

:::tip[Tuto pas à pas]
Captures, animations et dépannage pour vMix : [Tuto : NDI Camera dans vMix](/fr/ndi-camera/tutorial-vmix/).
:::

## Avant de commencer

- L'iPhone et l'ordinateur sont sur le **même réseau**. NDI demande une connexion rapide : Wi-Fi 5 GHz ou adaptateur Ethernet USB-C. Voir [Réseau](/fr/ndi-camera/network/).
- Stream Studio NDI Camera est ouverte sur l'iPhone.

## Étapes

1. Sur l'iPhone, touchez le bouton **Live**. Le badge affiche **LIVE** et le nom de votre caméra, par exemple « Stream Studio Cam A1B ».
2. Dans votre logiciel, ajoutez une entrée NDI :
   - **vMix** : **Add Input → NDI**, puis sélectionnez « Stream Studio Cam A1B ».
   - **Wirecast** : ajoutez un nouveau plan et choisissez votre iPhone parmi les sources NDI.
   - **TriCaster** : dans la configuration d'une entrée, choisissez votre iPhone parmi les sources NDI du réseau.
3. L'image apparaît. Sur l'iPhone, le badge affiche **1 connecté(s)**.

:::note[Capture d'écran]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
Capture d'écran à venir.
:::

## Tally

Quand votre logiciel envoie les informations de tally, l'iPhone les affiche :

- **Bordure rouge** et **À l'antenne** dans le badge : votre caméra est à l'antenne, sur la sortie programme.
- **Bordure verte** : votre caméra est en preview, prête à passer à l'antenne.

La personne filmée sait ainsi quand elle est à l'antenne. Voir [Multicam](/fr/ndi-camera/multicam/).

## Conseils

- Renommez la caméra dans **Réglages → Nom de l'appareil** (par exemple « Cam 1 – Animateur »). C'est ce nouveau nom que votre logiciel affiche.
- Si l'image se fige ou saccade, baissez la résolution à **720p** ou utilisez un câble. L'app affiche un bandeau rouge **Réseau saturé** quand le réseau ne suit pas.
- L'image suit l'orientation de l'iPhone au moment où vous lancez le live. Pour toujours envoyer en paysage, réglez **Réglages → Orientation → Toujours en paysage**.

:::tip[Pas de NDI ? Utilisez le lien navigateur]
vMix peut aussi afficher une page web comme entrée (**Web Browser**). Utilisez le lien `http://IP:8080` de l'app, exactement comme la [source Navigateur d'OBS](/fr/ndi-camera/obs/). Vous perdez le tally mais il faut beaucoup moins de débit.
:::

Si votre iPhone n'apparaît pas dans la liste, voir [Caméra introuvable](/fr/ndi-camera/troubleshooting/#caméra-introuvable-dans-obs-vmix-ou-zoom).
