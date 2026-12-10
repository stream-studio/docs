---
title: Looks et LUT
description: Préréglages de couleur, ajustements, lissage de la peau et import de votre propre LUT .cube.
---

Le panneau **Look** modifie les couleurs de votre image. Les looks s'appliquent à **tout ce que vous envoyez** (NDI®, navigateur, RTSP) et vous voyez le résultat dans l'aperçu de l'iPhone.

Touchez la pastille **Look** pour ouvrir le panneau.

:::note[Capture d'écran]
<!-- SCREENSHOT: the Look panel open on the iPhone, with presets, sliders and the LUT menu -->
Capture d'écran à venir.
:::

## Préréglages

Touchez un préréglage : **Naturel** (aucun effet), **Éclatant**, **Chaud**, **Froid**, **Film**, **N&B**, **Noir**.

## Ajustements

Affinez l'image avec les curseurs :

- **Contraste**
- **Saturation** (intensité des couleurs)
- **Luminosité**
- **Chaleur** (couleurs plus froides / plus chaudes)

La flèche à côté de chaque curseur le remet à zéro. Le bouton **Réinitialiser** remet tout le look au neutre.

## Lissage de la peau

Le curseur **Lissage de la peau** adoucit la peau et éclaircit légèrement l'image. Un petit peu suffit : commencez bas.

## Importer une LUT

Une LUT (Look-Up Table) est un étalonnage enregistré dans un fichier, souvent créé dans DaVinci Resolve, Premiere ou Final Cut. L'app accepte les **LUT 3D au format `.cube`**.

1. Enregistrez le fichier `.cube` sur votre iPhone, par exemple dans l'app **Fichiers** (AirDrop, iCloud Drive, pièce jointe d'e-mail…).
2. Dans le panneau **Look**, touchez le bouton **LUT : aucune**.
3. Choisissez **Importer une LUT .cube…** et sélectionnez le fichier.
4. La LUT est appliquée. Utilisez le curseur à côté de son nom pour régler l'**intensité** (de nulle à maximale).

Les LUT importées restent sur l'iPhone. Ouvrez le même menu pour passer de l'une à l'autre, choisissez **Aucune** pour désactiver la LUT, ou **Supprimer** la LUT actuelle.

:::caution
Si vous voyez **Ce fichier n'est pas une LUT 3D .cube valide.**, il s'agit probablement d'une LUT 1D ou d'un autre format. Exportez-la à nouveau en LUT 3D `.cube`.
:::

:::tip[Look et LUT depuis la télécommande]
Sur la [page de télécommande](/fr/ndi-camera/remote-control/), vous pouvez changer de préréglage, choisir une LUT importée et régler le lissage de la peau sans toucher l'iPhone.
:::

## Accorder plusieurs caméras

Quand vous filmez avec plusieurs iPhone (ou un iPhone et une autre caméra) :

1. Réglez le même **nombre d'images par seconde** et une **balance des blancs** fixe sur chaque caméra. Voir [Réglages de la caméra](/fr/ndi-camera/camera-settings/).
2. Utilisez l'exposition en mode **Verrou** ou **Manuel** pour que la luminosité ne varie pas.
3. Appliquez **le même look ou la même LUT** sur chaque iPhone.
4. Comparez les caméras côte à côte dans votre logiciel et ajustez **Chaleur** et **Luminosité** sur chacune jusqu'à ce qu'elles correspondent.

Votre look est enregistré : vous le retrouvez à la prochaine ouverture de l'app.
