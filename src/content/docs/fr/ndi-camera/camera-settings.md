---
title: Réglages de la caméra
description: Résolution, images par seconde, exposition, mise au point, balance des blancs, objectifs, stabilisation, HDR, miroir et orientation.
---

La plupart des réglages se trouvent à deux endroits :

- les **pastilles de panneaux** au-dessus de la barre du bas (**Caméra**, **Exposition**, **Zoom**, **Mise au point**…) : touchez une pastille pour ouvrir son panneau, touchez-la à nouveau pour le fermer ;
- **Réglages** (la pastille en forme d'engrenage) : résolution, images par seconde et options vidéo.

Vous pouvez aussi tout modifier depuis la [page de télécommande](/fr/ndi-camera/remote-control/).

## Résolution

**Réglages → Résolution** (accessible aussi en touchant la pastille réseau pendant le live) :

| Option | Quand l'utiliser |
|---|---|
| **720p · recommandé** (par défaut) | Fonctionne sur la plupart des réseaux Wi-Fi. |
| **1080p · Wi-Fi 5 GHz rapide** | Plus net, demande un Wi-Fi 5 GHz rapide. |
| **4K · câble USB-C conseillé** | Le plus net, idéal avec un adaptateur Ethernet USB-C. Proposé uniquement si l'objectif actuel gère la 4K. |

La résolution s'applique à toutes les sorties (NDI®, navigateur et RTSP). Les hautes résolutions comptent surtout pour NDI, qui demande beaucoup de débit. Voir [Réseau](/fr/ndi-camera/network/).

:::tip
Si vous utilisez la [source Navigateur d'OBS](/fr/ndi-camera/obs/), réglez sa largeur et sa hauteur en conséquence : 1280 × 720, 1920 × 1080 ou 3840 × 2160.
:::

## Images par seconde et scintillement

**Réglages → Vidéo → Images par seconde** : **25**, **30** (par défaut), **50** ou **60 fps**.

Les éclairages branchés sur le secteur pulsent à la fréquence du réseau électrique. Si le nombre d'images par seconde ne correspond pas, vous pouvez voir un **scintillement** ou des bandes qui défilent dans l'image.

| Où vous êtes | Secteur | Choisissez |
|---|---|---|
| Europe, Afrique, majeure partie de l'Asie, Australie | 50 Hz | **25** ou **50 fps** |
| Amérique du Nord, une partie de l'Amérique du Sud, Japon (est : 50 Hz, ouest : 60 Hz) | 60 Hz | **30** ou **60 fps** |

50 et 60 fps donnent des mouvements plus fluides mais consomment plus de batterie et de débit. Si l'objectif actuel ne peut pas atteindre la cadence choisie, l'app l'indique : **Cette caméra est limitée à … i/s dans cette résolution.**

## Exposition

Touchez la pastille **Exposition**. Trois modes :

- **Auto** : l'iPhone règle la luminosité tout seul. Utilisez la règle pour éclaircir ou assombrir l'image (**Luminosité** de −3 à +3 EV).
- **Verrou** : fige l'exposition actuelle. La luminosité ne change plus quand quelqu'un passe devant la caméra. Idéal pour un plan fixe.
- **Manuel** : réglez l'**ISO** (sensibilité) avec le curseur et choisissez une vitesse d'**Obturateur** (1/25 à 1/2000 s). En passant en Manuel, l'app part des valeurs automatiques actuelles : l'image ne saute pas.

:::tip[Vitesse d'obturation et scintillement]
Sous un éclairage 50 Hz, utilisez **1/50** ou **1/100**. Sous un éclairage 60 Hz, utilisez **1/60** ou **1/120**. Montez l'ISO si l'image est trop sombre, mais un ISO élevé ajoute du bruit.
:::

Seules les vitesses compatibles avec la cadence sont proposées : à 50 fps, par exemple, 1/25 n'est pas disponible.

L'exposition et la mise au point repassent en **Auto** à chaque ouverture de l'app.

## Mise au point

Touchez la pastille **Mise au point** :

- **Auto** : l'iPhone garde le sujet net. **Touchez l'image** pour faire la mise au point sur un point précis.
- **Verrou** : la mise au point reste à la distance actuelle. Pratique quand des personnes passent devant un sujet fixe (un produit, un tableau blanc).
- **Manuel** : réglez la distance de mise au point avec la règle.

Activez **Focus peaking** dans le panneau **Aides** pour voir ce qui est net. Voir [Aides à l'image](/fr/ndi-camera/assists/).

## Balance des blancs

La balance des blancs rend les blancs bien blancs, quelle que soit la lumière.

- Par défaut, l'iPhone la règle **automatiquement**.
- Sur la [page de télécommande](/fr/ndi-camera/remote-control/), utilisez le curseur **White balance** pour fixer une température entre 2500 K (lumière chaude, tungstène) et 9000 K (ombre, lumière froide), et le bouton **Auto** pour revenir en automatique.
- Pour rendre l'image un peu plus chaude ou plus froide, vous pouvez aussi utiliser le curseur **Chaleur** du panneau **Look**. Voir [Looks et LUT](/fr/ndi-camera/looks-and-luts/).

:::tip
En tournage multicam, réglez la même balance des blancs fixe sur chaque iPhone pour que les couleurs correspondent.
:::

## Objectifs et zoom

- Pastille **Caméra** → **Objectif** : choisissez parmi les objectifs de votre iPhone (grand-angle, ultra grand-angle, téléobjectif… selon le modèle).
- Bouton **Changer de caméra** (en bas à droite) : caméra avant ↔ arrière.
- **Zoom** : utilisez les boutons **Zoom -** / **Zoom +**, ou la pastille **Zoom** pour une règle précise.
- Bouton **Lampe** : allume la lampe de l'iPhone (caméra arrière).

## Cadre centré

Sur les iPhone dont la caméra avant est compatible, le panneau **Caméra** affiche **Cadre centré (vous garde dans le cadre)**. Une fois activé, la caméra vous suit et vous garde dans le cadre quand vous bougez.

## Stabilisation

**Réglages → Vidéo → Stabilisation** : **Désactivée** (par défaut), **Standard** ou **Cinématique**.

La stabilisation lisse les plans tenus à la main mais **ajoute un léger décalage** et recadre un peu l'image. Sur un trépied, laissez-la **Désactivée**.

## HDR

**Réglages → Vidéo → Vidéo HDR** élargit la plage entre zones sombres et zones claires, par exemple pour une personne devant une fenêtre. Disponible uniquement avec les objectifs et résolutions compatibles.

## Miroir

**Réglages → Vidéo → Inverser la caméra avant dans le flux (miroir)** (activé par défaut). Quand l'option est activée, l'image de la caméra avant est envoyée comme dans un miroir, telle que vous vous voyez sur l'iPhone. Désactivez-la si un texte derrière vous (une enseigne, un titre de livre) doit se lire correctement.

## Orientation

**Réglages → Vidéo → Orientation** :

- **Automatique** : le flux suit l'orientation de l'iPhone au moment où vous lancez le live.
- **Toujours en paysage** ou **Toujours en portrait** : l'app reste dans cette orientation.

Une fois le live lancé, l'orientation est **verrouillée** : le flux ne bascule pas si vous inclinez l'iPhone ou le posez à plat. Pour la changer, arrêtez le live, tournez l'iPhone et relancez.

## Nom de la caméra

**Réglages → Nom de l'appareil** est le nom affiché dans OBS, vMix, Zoom et les outils NDI. Donnez un nom différent à chaque iPhone en multicam. Voir [Multicam](/fr/ndi-camera/multicam/).
