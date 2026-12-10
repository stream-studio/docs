---
title: Regarder dans un navigateur
description: Regardez la caméra de votre iPhone dans n'importe quel navigateur web du même réseau, et partagez le lien.
---

N'importe quel appareil du même réseau peut regarder votre iPhone dans un navigateur web : un ordinateur, une tablette, un autre téléphone, une smart TV. Sans app, sans plugin. Cela fonctionne aussi sans NDI®.

## Ouvrir la page

1. Sur l'iPhone, touchez le bouton **Live**.
2. Sur l'autre appareil, ouvrez un navigateur (Chrome, Safari, Edge, Firefox…) et allez sur le lien affiché dans l'app, par exemple :

   ```
   http://192.168.1.42:8080
   ```

   Vous le trouverez dans la carte **Connectez votre logiciel** pendant le live, et à tout moment dans **Réglages → Pages navigateur → Aperçu OBS / navigateur**.
3. L'image s'affiche en plein écran.

:::note[Capture d'écran]
<!-- SCREENSHOT: the browser page showing the iPhone camera full screen -->
Capture d'écran à venir.
:::

## Ce que la page peut afficher

La page web est en anglais. Voici ce que signifient ses messages :

| Message | Signification |
|---|---|
| **Connecting…** | La page cherche l'iPhone. |
| **Waiting for the live to start…** | L'iPhone est trouvé mais le live n'est pas encore lancé. L'image apparaît toute seule quand vous touchez **Live**. |
| **Camera offline · reconnecting…** | La page n'arrive pas à joindre l'iPhone (app fermée, réseau différent…). Elle réessaie en continu. |
| Bouton **▶ Play** | Votre navigateur a bloqué la lecture automatique avec le son. Cliquez sur **Play**. |

Vous pouvez ouvrir la page **avant** de lancer le live : elle attend et se connecte automatiquement.

## Partager le lien

- Dans **Réglages → Pages navigateur**, touchez l'icône de partage à côté de **Aperçu OBS / navigateur** pour envoyer le lien par AirDrop, Messages, e-mail…
- Le lien ne fonctionne que pour les appareils du **même réseau local** que l'iPhone. Ce n'est pas un lien Internet public.
- Plusieurs navigateurs peuvent regarder en même temps. Chaque spectateur consomme un peu de débit montant sur l'iPhone : limitez-vous à quelques-uns.

:::tip[Vérifier la réception]
Pendant le live, touchez la pastille réseau en haut de l'écran. La section **Spectateurs navigateur (WebRTC)** indique le nombre de spectateurs, la latence, les pertes de paquets et la gigue.
:::

## Masquer le texte pour un affichage propre

Dans OBS, la page n'affiche jamais de texte. Dans un autre navigateur (par exemple pour afficher la caméra sur une TV ou un mur d'images), ajoutez `?clean` au lien pour masquer les messages d'état :

```
http://192.168.1.42:8080/?clean
```

## Voir aussi

- Afficher la page dans OBS : [OBS Studio](/fr/ndi-camera/obs/).
- Contrôler la caméra depuis un navigateur : [Télécommande](/fr/ndi-camera/remote-control/).
