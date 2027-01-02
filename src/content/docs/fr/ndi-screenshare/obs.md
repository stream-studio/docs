---
title: OBS Studio
description: Ajoutez l'écran, la caméra, les photos ou le PDF de votre téléphone dans OBS Studio comme source NDI® avec le plugin gratuit DistroAV, ou avec le Web Viewer sur Android.
---

OBS Studio ne reçoit pas le NDI® tout seul : il lui faut le plugin gratuit **DistroAV** (anciennement *obs-ndi*) et le **NDI Runtime**. Vous les installez une fois, puis votre téléphone apparaît dans OBS comme n'importe quelle source.

```text
Téléphone (ScreenShare)  ──Wi-Fi──▶  Box / routeur  ──Wi-Fi ou câble──▶  Ordinateur (OBS + DistroAV)
```

Sur Android, vous pouvez aussi vous passer du NDI et utiliser le lien du [Web Viewer](/fr/ndi-screenshare/web-viewer/) dans une source Navigateur (voir plus bas).

:::tip[Tuto pas à pas]
Captures, animations et dépannage : [Tuto : partager l'écran du téléphone dans OBS Studio](/fr/ndi-screenshare/tutorial-obs/).
:::

## 1. Installer DistroAV et le NDI Runtime

1. Suivez le [guide d'installation de DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) (en anglais) pour votre système (Windows, macOS ou Linux). Il installe le plugin et indique comment obtenir le **NDI Runtime**.
2. Redémarrez OBS.
3. Vérifiez : quand vous cliquez sur **+** sous **Sources**, la liste contient maintenant **NDI™ Source**.

:::caution[Pare-feu Windows]
La première fois qu'OBS reçoit du NDI, Windows peut demander s'il faut l'autoriser sur le réseau. Autorisez-le sur les **réseaux privés**, et vérifiez que votre Wi-Fi est défini comme réseau **Privé**, et non Public.
:::

## 2. Lancer le partage sur le téléphone

- **iPhone et iPad** : choisissez une source (par exemple **Écran**) et touchez **Démarrer**, puis **Démarrer la diffusion** dans le menu d'iOS. Pour la Caméra, les Photos et le PDF, touchez **Lancer la caméra**, **Lancer les photos** ou **Lancer le PDF**.
- **Android** : choisissez une source dans la barre du bas et touchez **Démarrer la diffusion**.

Le téléphone et l'ordinateur doivent être sur le **même réseau Wi-Fi**.

## 3. Ajouter la source NDI dans OBS

1. Sous **Sources**, cliquez sur **+** et choisissez **NDI™ Source**. Donnez-lui un nom (par exemple « Téléphone ») et cliquez sur **OK**.
2. Dans **Source name**, sélectionnez votre téléphone :
   - iPhone et iPad : « VOTRE-APPAREIL (Screenshare) »
   - Android : « VOTRE-APPAREIL (Android Screen) »
3. Cliquez sur **OK**. L'image apparaît, et l'app affiche **1** dans **Récepteurs NDI**.

Le son (son de vos apps, micro) arrive avec la source NDI. Vérifiez que la source n'est pas coupée dans le **Mélangeur audio** d'OBS.

:::tip[Ajoutez la source une fois pour toutes]
Laissez la source NDI dans votre scène. OBS n'affiche rien tant que le téléphone ne partage pas, et l'image revient dès que vous relancez, quelle que soit la source (Écran, Caméra, Photos ou PDF).
:::

:::tip[Ajuster l'image]
Faites un clic droit sur la source, puis **Transformer → Adapter à l'écran**. Un écran de téléphone partagé en portrait est étroit : placez-le sur un côté de votre scène, ou partagez en **Paysage** sur Android.
:::

## Pas de NDI ? Le Web Viewer (Android)

Sur Android, l'app fournit aussi un lien privé **Web Viewer**, par exemple `http://192.168.1.42:8080/?k=…`. Dans OBS :

1. Sous **Sources**, cliquez sur **+** et choisissez **Navigateur**.
2. Dans **URL**, collez le lien complet copié depuis l'app (avec la fin `?k=…`).
3. Réglez **Largeur** sur 1920 et **Hauteur** sur 1080 (ou 1080 × 1920 pour une diffusion en portrait).
4. Cochez **Contrôler l'audio via OBS** pour récupérer le son dans OBS.

Tous les détails : [Web Viewer](/fr/ndi-screenshare/web-viewer/). Le Web Viewer n'existe pas sur iPhone et iPad.

## La source n'apparaît pas dans la liste ?

- Le partage est-il lancé sur le téléphone ?
- Même réseau Wi-Fi, sans isolation des clients (réseaux invités) ?
- Pare-feu : OBS est-il autorisé sur les réseaux privés ?
- Sur iPhone et iPad : le **Réseau local** est-il autorisé pour ScreenShare dans les **Réglages** d'iOS ?

La liste complète : [Dépannage](/fr/ndi-screenshare/troubleshooting/).
