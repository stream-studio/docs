---
title: Les quatre sources
description: Partagez votre écran, votre caméra avec le son, un diaporama de photos ou des slides PDF comme source NDI®, sur iPhone, iPad et Android.
---

NDI ScreenShare envoie **une seule source à la fois**. Choisissez-la avant de démarrer : pendant le direct, le sélecteur de source est verrouillé (**Arrêtez la diffusion pour changer de source.**).

Quelle que soit la source, votre logiciel voit la **même source NDI** : vous passez de l'écran à un PDF sans toucher à OBS ni à vMix.

## Écran

Tout ce qui s'affiche sur votre écran : apps, jeux, présentations, avec le son de vos apps.

### Sur iPhone et iPad

1. Choisissez la tuile **Écran** et touchez **Démarrer**.
2. Le menu de diffusion d'iOS s'ouvre. Choisissez **ScreenShare**.
3. Pour envoyer aussi votre voix, activez le **micro** dans ce menu.
4. Touchez **Démarrer la diffusion**. Après un court compte à rebours, tout votre écran est envoyé.

Vous pouvez maintenant quitter l'app et ouvrir celle que vous voulez montrer : l'écran reste partagé. Pour arrêter, revenez dans ScreenShare et touchez **Arrêter**, ou touchez l'indicateur rouge en haut de l'écran et arrêtez la diffusion.

:::caution[Image noire dans certaines apps]
Les apps qui protègent leurs vidéos (la plupart des services de streaming) envoient une image noire : c'est leur protection anticopie, pas un bug.
:::

### Sur Android

1. Dans la barre du bas, choisissez **Écran**.
2. Choisissez **Portrait** ou **Paysage**, selon la façon dont vous tiendrez le téléphone.
3. Touchez **Démarrer la diffusion**.
4. La première fois, l'écran **Son de vos apps** explique pourquoi Android exige l'autorisation du micro pour capter le son de vos apps. Rien n'est enregistré : le son part directement vers votre récepteur. Touchez **Autoriser**, ou **Continuer sans le son** pour ne partager que l'image.
5. Acceptez la demande de capture d'écran d'Android.

Une notification (**Partage d'écran en cours**) reste visible pendant le direct ; son bouton **Arrêter** coupe la diffusion. Android peut aussi arrêter la capture de lui-même, par exemple depuis l'indicateur de la barre d'état ou quand vous verrouillez le téléphone.

:::note
Certaines apps ne laissent pas Android capter leur son ou leur image. Elles restent alors muettes ou noires dans la diffusion.
:::

## Caméra

La caméra avant ou arrière, en direct en 1080p, avec le micro du téléphone.

1. Choisissez **Caméra**.
2. Choisissez **Caméra avant** ou **Caméra arrière**. Sur Android, choisissez aussi **Portrait** ou **Paysage**.
3. Choisissez **Son activé** ou **Son coupé**.
4. Touchez **Lancer la caméra** (iPhone/iPad) ou **Démarrer la diffusion** (Android). L'aperçu s'affiche au démarrage de la diffusion.

La première fois, l'app demande l'accès à la **caméra** et au **micro**. Si vous refusez le micro, vous pouvez quand même diffuser sans le son ; l'app affiche **Activer le son** pour l'autoriser plus tard. Si l'accès à la caméra a été refusé, l'app affiche **L'accès à la caméra est nécessaire pour cette source. Vous pouvez l'autoriser dans les réglages de l'app.** avec un bouton pour ouvrir les réglages.

:::tip[Besoin de réglages caméra pro ?]
Pour la mise au point et l'exposition manuelles, la balance des blancs, le zoom et la 4K, utilisez notre app [NDI Camera](/fr/ndi-camera/).
:::

## Photos

Un diaporama piloté depuis votre téléphone.

1. Choisissez **Photos**, puis **Choisir des photos** et sélectionnez-les dans votre photothèque ou votre galerie.
2. Touchez **Lancer les photos** (iPhone/iPad) ou **Démarrer la diffusion** (Android).
3. Changez de photo avec **Précédent** et **Suivant**. Le compteur indique où vous en êtes, par exemple **Photo 2 / 8**.

Chaque photo est envoyée en **1920 × 1080**, centrée sur un fond noir (les photos en portrait ont des bandes noires sur les côtés). **Changer de photos** permet de faire une autre sélection.

## PDF

Présentez un PDF comme des slides : tournez les pages depuis votre téléphone, le récepteur affiche la page en cours en 1080p.

1. Choisissez **PDF**, puis **Ouvrir un PDF** et choisissez votre fichier (app Fichiers, Google Drive…).
2. Touchez **Lancer le PDF** (iPhone/iPad) ou **Démarrer la diffusion** (Android).
3. Tournez les pages avec **Précédent** et **Suivant** (**Page 3 / 12**).

Chaque page est envoyée en **1920 × 1080**, centrée dans l'image (bandes blanches sur iPhone et iPad, noires sur Android). Exportez vos slides en PDF depuis PowerPoint, Keynote ou Google Slides au format **16:9** pour remplir toute l'image. **Ouvrir un autre PDF** permet de changer de fichier.

Si vous voyez **Impossible d'ouvrir ce PDF (fichier protégé ou endommagé).**, retirez la protection par mot de passe ou exportez à nouveau le PDF.

## Bon à savoir

- **Sur iPhone et iPad**, la Caméra, les Photos et le PDF sont envoyés par l'app elle-même : gardez ScreenShare **ouverte et au premier plan**. Seule la source **Écran** continue quand vous quittez l'app.
- **Sur Android**, toutes les sources continuent en arrière-plan. La notification indique ce qui est envoyé (**Partage d'écran en cours**, **Diffusion de la caméra**, **Diffusion photos / PDF**) et propose un bouton **Arrêter**.
- La version gratuite ajoute un filigrane sur toutes les sources. Voir [ScreenShare Pro](/fr/ndi-screenshare/pro/).
