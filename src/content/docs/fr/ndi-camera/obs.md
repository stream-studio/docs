---
title: OBS Studio
description: Affichez votre iPhone dans OBS Studio avec une source Navigateur (recommandé, rien à installer) ou avec NDI®.
---

Il y a deux façons d'afficher votre iPhone dans OBS Studio. Nous recommandons la **source Navigateur** : rien à installer, et elle fonctionne sur n'importe quel réseau. Si vous avez besoin du délai le plus faible ou du tally, utilisez plutôt [NDI®](#vous-préférez-ndi-).

## Recommandé : la source Navigateur

### Avant de commencer

- L'iPhone et l'ordinateur sont sur le **même réseau Wi-Fi** (ou l'iPhone utilise un adaptateur Ethernet USB-C).
- Stream Studio NDI Camera est **ouverte** sur l'iPhone.

### Étapes

1. Sur l'iPhone, touchez le bouton **Live**. La carte **Connectez votre logiciel** affiche votre lien, par exemple `http://192.168.1.42:8080`.
   Vous le trouvez aussi à tout moment dans **Réglages → Pages navigateur → Aperçu OBS / navigateur**.
2. Dans OBS, sous **Sources**, cliquez sur **+** et choisissez **Navigateur**. Donnez-lui un nom (par exemple « iPhone ») et cliquez sur **OK**.
3. Dans **URL**, collez le lien de l'app.
4. Réglez **Largeur** et **Hauteur** selon la résolution choisie dans l'app :

   | Résolution dans l'app | Largeur | Hauteur |
   |---|---|---|
   | 720p (par défaut) | 1280 | 720 |
   | 1080p | 1920 | 1080 |
   | 4K | 3840 | 2160 |

   La carte de l'app indique les valeurs exactes pour votre résolution actuelle. Si vous filmez en **portrait**, inversez largeur et hauteur (par exemple 720 × 1280).
5. Cochez **Contrôler l'audio via OBS** pour récupérer le son de l'iPhone dans OBS.
6. Cliquez sur **OK**. L'image apparaît.

:::note[Capture d'écran]
<!-- SCREENSHOT: OBS Browser source properties with URL http://IP:8080, width 1280, height 720 and "Control audio via OBS" ticked -->
Capture d'écran à venir.
:::

:::tip[L'image apparaît toute seule]
Vous pouvez ajouter la source Navigateur **avant** de lancer le live. OBS affiche du noir jusqu'à ce que vous touchiez **Live**, puis l'image apparaît automatiquement. Si vous arrêtez puis relancez le live, elle revient d'elle-même. Inutile d'actualiser.
:::

Dans OBS, la page n'affiche **aucun texte** par-dessus votre image (pas de message « Connecting… ») : vous voyez seulement du noir pendant l'attente, puis votre caméra.

:::tip[Envoyer le lien sur votre ordinateur]
À côté du lien dans l'app, touchez l'icône de copie, ou l'icône de partage pour l'envoyer par AirDrop, Messages ou e-mail.
:::

### Bon à savoir

- Le lien reste le même tant que votre iPhone garde la même adresse sur le réseau. Si l'adresse change (nouveau Wi-Fi, redémarrage de la box), mettez à jour l'URL dans les propriétés de la source.
- Gardez l'app **ouverte et au premier plan** sur l'iPhone.
- S'il n'y a pas de son, vérifiez que **Contrôler l'audio via OBS** est coché et que la source n'est pas coupée dans le **Mixeur audio**. Voir [Audio](/fr/ndi-camera/audio/).

## Vous préférez NDI® ?

:::tip[Tuto pas à pas]
Captures, animations et dépannage pour NDI dans OBS : [Tuto : NDI Camera dans OBS Studio](/fr/ndi-camera/tutorial-obs/).
:::


NDI est un standard professionnel de vidéo sur réseau. Dans OBS, il demande un peu plus de préparation.

**Avantages**

- Le **délai le plus faible**.
- Le **tally** : une bordure rouge sur l'iPhone quand votre caméra est à l'antenne, verte quand elle est en preview. Pratique en multicam.
- Idéal pour les installations [multicam](/fr/ndi-camera/multicam/).

**Inconvénients**

- Deux installations gratuites sur l'ordinateur : le plugin **DistroAV** et le **NDI Runtime**.
- Un **réseau rapide** : environ 45 Mbit/s en 720p, 100 Mbit/s en 1080p et 400 Mbit/s en 4K. Utilisez le Wi-Fi 5 GHz ou, mieux, un câble. Voir [Réseau](/fr/ndi-camera/network/).

### Étapes

1. Sur l'ordinateur, installez le plugin **DistroAV** pour OBS et le **NDI Runtime** en suivant le [guide d'installation de DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) (en anglais). Redémarrez OBS.
   Dans l'app, la section **Vous préférez NDI® ?** de la carte d'aide propose un bouton **Envoyer le lien d'installation de DistroAV sur mon ordinateur**.
2. Sur l'iPhone, touchez le bouton **Live**.
3. Dans OBS, sous **Sources**, cliquez sur **+** et choisissez **NDI™ Source**.
4. Dans **Source name**, sélectionnez votre iPhone, par exemple « Stream Studio Cam A1B ». Cliquez sur **OK**.

:::note[Capture d'écran]
<!-- SCREENSHOT: OBS NDI Source properties with the iPhone selected in "Source name" -->
Capture d'écran à venir.
:::

:::tip
Le nom affiché dans OBS est le **Nom de l'appareil** défini dans **Réglages**. Choisissez un nom clair comme « iPhone – Plan large », surtout si vous utilisez plusieurs iPhone.
:::

Si l'iPhone n'apparaît pas dans la liste, voir [Caméra introuvable](/fr/ndi-camera/troubleshooting/#caméra-introuvable-dans-obs-vmix-ou-zoom).
