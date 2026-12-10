---
title: Multicam
description: Utilisez plusieurs iPhone à la fois, avec des noms uniques et le tally.
---

Utilisez plusieurs iPhone pour un tournage multicam : un plan large, un gros plan, une vue de dessus… Chaque iPhone fait tourner Stream Studio NDI Camera et apparaît comme une source distincte.

## 1. Donnez un nom unique à chaque iPhone

Ouvrez **Réglages → Nom de l'appareil** sur chaque iPhone et donnez-lui un nom clair et différent, par exemple :

- `Cam 1 – Large`
- `Cam 2 – Animateur`
- `Cam 3 – Table`

C'est le nom affiché dans OBS, vMix, Zoom et les outils NDI®. Les nouvelles installations reçoivent déjà un nom unique (« Stream Studio Cam » suivi de 3 caractères), mais un nom clair fait gagner du temps sur le plateau.

## 2. Choisissez comment vous connecter

| | NDI | Lien navigateur |
|---|---|---|
| **Trouver les caméras** | Par leur nom, dans la liste NDI de votre logiciel | Un lien par iPhone (chacun a sa propre adresse IP) |
| **Tally** | Oui | Non |
| **Réseau** | Lourd : environ 45 / 100 / 400 Mbit/s par caméra en 720p / 1080p / 4K | Léger : quelques Mbit/s par caméra |
| **Idéal pour** | vMix, TriCaster, OBS avec DistroAV, sur un réseau câblé ou un bon Wi-Fi 5 GHz | OBS sur un Wi-Fi ordinaire |

:::caution[Additionnez les débits]
En NDI, trois iPhone en 1080p demandent environ 300 Mbit/s sur le même réseau. Passez en 720p, utilisez le Wi-Fi 5 GHz ou des [adaptateurs Ethernet USB-C](/fr/ndi-camera/network/#loption-la-plus-fiable--un-adaptateur-ethernet-usb-c).
:::

## 3. Utilisez le tally

En NDI, quand votre logiciel envoie le tally :

- une **bordure rouge** sur l'iPhone (et **À l'antenne** dans le badge) signifie que cette caméra est **à l'antenne, sur la sortie programme** ;
- une **bordure verte** signifie qu'elle est en **preview**, prête à passer à l'antenne.

La personne filmée sait ainsi quel iPhone regarder. La [page de télécommande](/fr/ndi-camera/remote-control/) affiche le même état (**ON AIR** / **PREVIEW**).

## Conseils

- Réglez le **même nombre d'images par seconde** sur chaque iPhone (25/50 fps dans les pays en 50 Hz, 30/60 fps dans les pays en 60 Hz).
- Accordez les couleurs : balance des blancs fixe, exposition verrouillée et même look. Voir [Looks et LUT](/fr/ndi-camera/looks-and-luts/#accorder-plusieurs-caméras).
- Ouvrez un onglet de [télécommande](/fr/ndi-camera/remote-control/) par iPhone sur un ordinateur ou une tablette pour régler toutes les caméras depuis un seul endroit.
- Branchez chaque iPhone sur secteur pour les longues sessions.
