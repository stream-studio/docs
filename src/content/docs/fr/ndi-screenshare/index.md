---
title: NDI ScreenShare
description: Envoyez l'écran, la caméra, les photos ou un PDF de votre téléphone vers OBS, vMix ou Wirecast comme source NDI®, en Wi-Fi. Sans câble ni carte d'acquisition.
sidebar:
  label: Présentation
---

**NDI ScreenShare** (qui s'appelle **ScreenShare** sur iPhone et iPad) transforme votre téléphone en source NDI® sur votre réseau local. Votre ordinateur reçoit l'image en Wi-Fi, sans câble ni carte d'acquisition, dans OBS Studio, vMix, Wirecast ou toute app qui reçoit le NDI.

## Quatre sources, une seule app

Choisissez quoi envoyer. Votre logiciel de production voit toujours la **même source NDI**, quoi que vous partagiez.

| Source | Ce qui est envoyé | Son |
|---|---|---|
| **Écran** | Tout ce qui s'affiche : apps, jeux, présentations | Son de vos apps (et votre voix sur iPhone si vous activez le micro) |
| **Caméra** | Caméra avant ou arrière, en direct, en 1080p | Micro du téléphone (facultatif) |
| **Photos** | Un diaporama de photos de votre photothèque, en 1080p | Aucun |
| **PDF** | Vos slides, page par page, en 1080p | Aucun |

Le détail de chaque source : [Les quatre sources](/fr/ndi-screenshare/sources/).

## iPhone/iPad ou Android : les différences

| | iPhone et iPad | Android |
|---|---|---|
| **Nom de l'app** | ScreenShare | NDI ScreenShare |
| **Nom de la source NDI** | « VOTRE-APPAREIL (Screenshare) » | « VOTRE-APPAREIL (Android Screen) » |
| **Lancer le partage d'écran** | Par le menu de diffusion d'iOS, bouton **Démarrer la diffusion** | Bouton **Démarrer la diffusion**, puis la demande de capture d'écran d'Android |
| **Partage d'écran en arrière-plan** | Oui, vous pouvez quitter l'app | Oui, une notification indique que vous êtes en direct |
| **Caméra, Photos, PDF** | Gardez l'app ouverte | Continuent en arrière-plan |
| **Web Viewer (lien navigateur)** | Non | Oui, voir [Web Viewer](/fr/ndi-screenshare/web-viewer/) |

La première partie du nom de la source NDI est le nom réseau de votre appareil : elle change d'un téléphone à l'autre. La partie entre parenthèses est toujours la même.

## Ce qu'il vous faut

- Un téléphone ou une tablette avec l'app installée : iPhone ou iPad sous iOS 17.5 ou plus récent, ou Android 12 ou plus récent.
- Un ordinateur sur le **même réseau** que le téléphone (même Wi-Fi, idéalement en 5 GHz ; l'ordinateur peut aussi être relié par câble à la même box ou au même routeur).
- Le NDI sur l'ordinateur :
  - **OBS Studio** : le plugin gratuit **DistroAV** et le **NDI Runtime**. Voir [OBS Studio](/fr/ndi-screenshare/obs/).
  - **vMix** et **Wirecast** : rien à installer, ils reçoivent le NDI d'origine. Voir [vMix et Wirecast](/fr/ndi-screenshare/vmix-wirecast/).
- Quand l'app le demande, autorisez le **Réseau local** (iPhone/iPad). Sans cette autorisation, votre ordinateur ne trouve pas le téléphone.

## Démarrage rapide

### Sur iPhone et iPad

1. Ouvrez **ScreenShare**. La première fois, la présentation demande l'accès au **Réseau local** : touchez **Autoriser le réseau local**.
2. Connectez l'iPhone et l'ordinateur au même réseau Wi-Fi.
3. Choisissez la tuile **Écran** et touchez **Démarrer**. Le menu de diffusion d'iOS s'ouvre : choisissez **ScreenShare**, activez le micro si vous voulez envoyer votre voix, puis touchez **Démarrer la diffusion**.
4. Sur l'ordinateur, ajoutez une source NDI et choisissez « VOTRE-APPAREIL (Screenshare) ». Dans OBS : **Sources → + → NDI™ Source**. Voir [OBS Studio](/fr/ndi-screenshare/obs/).
5. L'app affiche **EN DIRECT** et le nombre de **Récepteurs NDI**. Vous êtes en direct !

Pour arrêter, touchez **Arrêter** dans l'app, ou l'indicateur rouge d'enregistrement en haut de l'écran.

### Sur Android

1. Ouvrez **NDI ScreenShare** et choisissez **Écran** dans la barre du bas.
2. Connectez le téléphone et l'ordinateur au même réseau Wi-Fi.
3. Choisissez **Portrait** ou **Paysage**, puis touchez **Démarrer la diffusion**.
4. La première fois, l'app explique le **Son de vos apps** : touchez **Autoriser** pour envoyer le son de vos apps, ou **Continuer sans le son**. Acceptez ensuite la demande de capture d'écran d'Android.
5. Sur l'ordinateur, ajoutez une source NDI et choisissez « VOTRE-APPAREIL (Android Screen) ». Pas de NDI dans votre logiciel ? Utilisez plutôt le lien du [Web Viewer](/fr/ndi-screenshare/web-viewer/).
6. L'app affiche le nombre de **Récepteurs NDI** et de **Spectateurs web**. Une notification reste visible pendant le direct, avec un bouton **Arrêter**.

:::tip[Activez Ne pas déranger]
Quand vous partagez l'écran, les notifications qui s'affichent sont envoyées aussi. Activez **Ne pas déranger** avant de passer en direct.
:::

:::note[Version gratuite]
L'app est gratuite et toutes les sources fonctionnent. La version gratuite ajoute un filigrane à l'image ; [ScreenShare Pro](/fr/ndi-screenshare/pro/) le retire.
:::

## Pour aller plus loin

- [OBS Studio](/fr/ndi-screenshare/obs/) : installer DistroAV et ajouter la source NDI.
- [vMix et Wirecast](/fr/ndi-screenshare/vmix-wirecast/) : ajouter une entrée NDI.
- [Web Viewer](/fr/ndi-screenshare/web-viewer/) (Android) : regarder dans n'importe quel navigateur, ou dans OBS sans NDI.
- [Dépannage](/fr/ndi-screenshare/troubleshooting/) : source invisible, retard, pas de son, filigrane.

---

NDI® est une marque déposée de Vizrt NDI AB.
