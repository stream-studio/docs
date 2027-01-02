---
title: "Tuto : NDI Camera dans OBS Studio avec NDI®"
description: "Pas à pas : installer DistroAV, lancer le live sur votre iPhone ou téléphone Android, ajouter la NDI Source dans OBS, puis régler le son, le délai et la qualité."
sidebar:
  label: "Tuto : OBS + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tuto : NDI Camera dans OBS Studio avec NDI®\",\"description\":\"Pas à pas : installer DistroAV, lancer le live sur votre iPhone ou téléphone Android, ajouter la NDI Source dans OBS, puis régler le son, le délai et la qualité.\",\"inLanguage\":\"fr\",\"totalTime\":\"PT10M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"OBS Studio\"},{\"@type\":\"HowToTool\",\"name\":\"DistroAV\"},{\"@type\":\"HowToTool\",\"name\":\"NDI Runtime\"},{\"@type\":\"HowToTool\",\"name\":\"Stream Studio NDI Camera\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Installer DistroAV et le NDI Runtime\",\"text\":\"OBS Studio ne reçoit pas NDI® tout seul. À installer une fois : - OBS Studio 31.1.1 ou plus récent. - Le plugin gratuit DistroAV (ex-*obs-ndi*) et le NDI Runtime 6 dont il a besoin. Suivez le guide d'installation de DistroAV (en anglais) : - Windows : lancez l'installateur depuis les versions de DistroAV, ou dans un terminal : winget install --exact --id DistroAV.DistroAV. S'il manque le NDI Runtime, téléchargez-le sur ndi.link/NDIRedistV6. - Mac : installez le .pkg depuis les versions de DistroAV (ou avec Homebrew, voir le guide) et le NDI Runtime depuis ndi.link/NDIRedistV6Apple. - Redémarre\",\"image\":\"https://docs.stream.studio/media/tutos/obs-01-ndi-source-in-menu.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Nommer le téléphone et choisir la qualité\",\"text\":\"Ouvrez Stream Studio NDI Camera. - Nom : sur iPhone, Réglages → Nom de l'appareil ; sur Android, Réglages → Nom de l'appareil. C'est le nom qu'OBS affichera. Donnez un nom différent à chaque téléphone, par exemple « iPhone – Cam 1 ». - Résolution : 720p · recommandé pour commencer. 1080p sur un Wi-Fi 5 GHz rapide, 4K avec un adaptateur Ethernet USB-C. - Images par seconde (Vidéo → Images par seconde) : 25 ou 50 sous un éclairage 50 Hz (Europe…), 30 ou 60 sous un éclairage 60 Hz (Amérique du Nord…). Cela évite le scintillement. Sur iPhone, autorisez le Réseau local quand l'app le demande : sans\",\"image\":\"https://docs.stream.studio/media/tutos/nc-02-settings-iphone-fr.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"Lancer le live\",\"text\":\"Touchez Live (iPhone) ou Lancer le live (Android). Le badge affiche LIVE (EN DIRECT sur Android) et le nom de votre caméra. L'ordinateur ne voit le téléphone que pendant le live.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-03-live-iphone-fr.jpg\"},{\"@type\":\"HowToStep\",\"position\":4,\"name\":\"Ajouter une NDI Source dans OBS\",\"text\":\"Dans OBS, sous Sources, cliquez sur + et choisissez NDI Source. Gardez Create new, tapez un nom (par exemple « iPhone – Cam 1 ») et cliquez sur OK.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-04-create-source.jpg\"},{\"@type\":\"HowToStep\",\"position\":5,\"name\":\"Choisir votre téléphone dans Source name\",\"text\":\"La fenêtre des propriétés s'ouvre. Dépliez la liste Source name et choisissez votre téléphone. NDI affiche les sources sous la forme « NOM-RÉSEAU (nom de la caméra) », par exemple « IPHONE (iPhone – Cam 1) » : cherchez le nom de votre caméra entre parenthèses. L'image apparaît dans l'aperçu. Cliquez sur OK. Le téléphone n'est pas dans la liste ? Voir Dépannage plus bas.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-05-source-name.jpg\"},{\"@type\":\"HowToStep\",\"position\":6,\"name\":\"Ajuster l'image et vérifier la connexion\",\"text\":\"Clic droit sur la source → Transform → Fit to screen (Ctrl+F sur Windows, Cmd+F sur Mac). Sur le téléphone, le badge affiche maintenant 1 connecté(s). Laissez la source dans votre scène : OBS n'affiche rien tant que le téléphone n'est pas en live, et l'image revient toute seule quand vous relancez le live.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-06-in-scene.jpg\"},{\"@type\":\"HowToStep\",\"position\":7,\"name\":\"Le son\",\"text\":\"En NDI, le son du téléphone arrive avec l'image : il apparaît dans le mixeur audio d'OBS sous le nom de la source. Choisissez le micro dans le panneau Audio de l'app (micro intégré, micro filaire, AirPods…). Le bouton micro ne doit pas être rouge (coupé). Son en avance ou en retard sur l'image ? Dans le mixeur audio, ouvrez le menu de la source → Advanced Audio Properties et ajustez Sync Offset.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-07-audio-mixer.jpg\"}]}"
---

Ce tuto connecte **Stream Studio NDI Camera** (iPhone ou Android) à **OBS Studio** en NDI® : le délai le plus faible et le tally. Comptez 10 minutes la première fois, puis quelques secondes. Pas envie d'installer NDI ? La [source Navigateur](/fr/ndi-camera/obs/) fonctionne sans rien installer.

:::note[Vidéo du tuto]
La vidéo complète du tuto arrive bientôt.
<!-- YOUTUBE: youtube-nc-obs-fr (embed here when published) -->
:::

## Avant de commencer

- Le téléphone et l'ordinateur sont sur le **même réseau** : même Wi-Fi, idéalement en **5 GHz** (ou Wi-Fi 6), ou l'ordinateur branché en câble sur la même box. Pas de réseau invité, pas de données mobiles.
- NDI® est gourmand : environ **45 Mbit/s en 720p**, **100 Mbit/s en 1080p** et **400 Mbit/s en 4K**, par récepteur. Commencez en **720p**.

## 1. Installer DistroAV et le NDI Runtime

OBS Studio ne reçoit pas NDI® tout seul. À installer une fois :

- **OBS Studio 31.1.1 ou plus récent**.
- Le plugin gratuit **DistroAV** (ex-*obs-ndi*) et le **NDI Runtime 6** dont il a besoin. Suivez le [guide d'installation de DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) (en anglais) :
  - **Windows** : lancez l'installateur depuis les [versions de DistroAV](https://github.com/DistroAV/DistroAV/releases), ou dans un terminal : `winget install --exact --id DistroAV.DistroAV`. S'il manque le NDI Runtime, téléchargez-le sur [ndi.link/NDIRedistV6](https://ndi.link/NDIRedistV6).
  - **Mac** : installez le `.pkg` depuis les [versions de DistroAV](https://github.com/DistroAV/DistroAV/releases) (ou avec Homebrew, voir le guide) et le NDI Runtime depuis [ndi.link/NDIRedistV6Apple](https://ndi.link/NDIRedistV6Apple).
- **Redémarrez OBS.** Sous **Sources**, cliquez sur **+** : la liste contient maintenant **NDI Source**.

<figure class="tuto-shot" id="media-obs-01-ndi-source-in-menu"><img src="/media/tutos/obs-01-ndi-source-in-menu.jpg" alt="OBS Studio : le menu + du dock Sources affiche NDI Source une fois DistroAV installé." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Après l&#x27;installation de DistroAV et le redémarrage d&#x27;OBS, NDI Source apparaît dans le menu +.</figcaption></figure>


## 2. Nommer le téléphone et choisir la qualité

Ouvrez **Stream Studio NDI Camera**.

- **Nom** : sur iPhone, **Réglages → Nom de l'appareil** ; sur Android, **Réglages → Nom de l'appareil**. C'est le nom qu'OBS affichera. Donnez un nom différent à chaque téléphone, par exemple « iPhone – Cam 1 ».
- **Résolution** : **720p · recommandé** pour commencer. **1080p** sur un Wi-Fi 5 GHz rapide, **4K** avec un adaptateur Ethernet USB-C.
- **Images par seconde** (**Vidéo → Images par seconde**) : **25 ou 50** sous un éclairage 50 Hz (Europe…), **30 ou 60** sous un éclairage 60 Hz (Amérique du Nord…). Cela évite le scintillement.

Sur iPhone, autorisez le **Réseau local** quand l'app le demande : sans lui, l'ordinateur ne voit pas l'iPhone.

<figure class="tuto-shot" id="media-nc-02-settings-iphone"><img src="/media/tutos/nc-02-settings-iphone-fr.jpg" alt="NDI Camera sur iPhone, Réglages : Nom de l&#x27;appareil, Résolution 720p et Images par seconde." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Donnez un nom clair au téléphone : c&#x27;est ce nom que vous choisirez dans votre logiciel.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-02-settings-android"><img src="/media/tutos/nc-02-settings-android.jpg" alt="NDI Camera sur Android, Réglages : Nom de l&#x27;appareil, Résolution 720p et Images par seconde." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Sur Android, les mêmes réglages sont dans le panneau Réglages.</figcaption></figure>


## 3. Lancer le live

Touchez **Live** (iPhone) ou **Lancer le live** (Android). Le badge affiche **LIVE** (**EN DIRECT** sur Android) et le nom de votre caméra. L'ordinateur ne voit le téléphone **que pendant le live**.

<figure class="tuto-shot" id="media-nc-03-live-iphone"><img src="/media/tutos/nc-03-live-iphone-fr.jpg" alt="NDI Camera sur iPhone pendant le live : le badge LIVE affiche le nom de la caméra." width="1600" height="740" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Touchez Live : l&#x27;ordinateur ne voit le téléphone que pendant le live.</figcaption></figure>


## 4. Ajouter une NDI Source dans OBS

Dans OBS, sous **Sources**, cliquez sur **+** et choisissez **NDI Source**. Gardez **Create new**, tapez un nom (par exemple « iPhone – Cam 1 ») et cliquez sur **OK**.

<figure class="tuto-shot" id="media-nc-obs-04-create-source"><img src="/media/tutos/nc-obs-04-create-source.jpg" alt="OBS Studio : nommer la nouvelle NDI Source avant de cliquer sur OK." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Nommez la source comme la caméra, par exemple « iPhone – Cam 1 ».</figcaption></figure>


## 5. Choisir votre téléphone dans Source name

La fenêtre des propriétés s'ouvre. Dépliez la liste **Source name** et choisissez votre téléphone. NDI affiche les sources sous la forme « NOM-RÉSEAU (nom de la caméra) », par exemple « IPHONE (iPhone – Cam 1) » : cherchez le nom de votre caméra entre parenthèses. L'image apparaît dans l'aperçu. Cliquez sur **OK**.

<figure class="tuto-loop" id="media-nc-obs-loop-select-source"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/nc-obs-loop-select-source.jpg" width="1280" height="720" aria-label="Animation : dans les propriétés de la NDI Source, ouvrir Source name, choisir le téléphone, l&#x27;image apparaît, cliquer sur OK." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/nc-obs-loop-select-source.webm" type="video/webm" /><source src="/media/tutos/nc-obs-loop-select-source.mp4" type="video/mp4" /></video><figcaption>Animation · dans les propriétés de la NDI Source, ouvrir Source name, choisir le téléphone, l&#x27;image apparaît, cliquer sur OK.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-obs-05-source-name"><img src="/media/tutos/nc-obs-05-source-name.jpg" alt="Propriétés de la NDI Source dans OBS Studio : le téléphone choisi dans la liste Source name." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>La liste affiche « NOM-RÉSEAU (nom de la caméra) » : choisissez celle qui porte le nom de votre caméra.</figcaption></figure>

Le téléphone n'est pas dans la liste ? Voir [Dépannage](#dépannage) plus bas.

## 6. Ajuster l'image et vérifier la connexion

Clic droit sur la source → **Transform → Fit to screen** (Ctrl+F sur Windows, Cmd+F sur Mac). Sur le téléphone, le badge affiche maintenant **1 connecté(s)**.

<figure class="tuto-shot" id="media-nc-obs-06-in-scene"><img src="/media/tutos/nc-obs-06-in-scene.jpg" alt="OBS Studio affiche la caméra de l&#x27;iPhone plein cadre dans la scène." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Clic droit sur la source → Transform → Fit to screen. Sur le téléphone, le badge affiche « 1 connecté(s) ».</figcaption></figure>

Laissez la source dans votre scène : OBS n'affiche rien tant que le téléphone n'est pas en live, et l'image revient toute seule quand vous relancez le live.

## 7. Le son

En NDI, le son du téléphone arrive **avec l'image** : il apparaît dans le **mixeur audio** d'OBS sous le nom de la source. Choisissez le micro dans le panneau **Audio** de l'app (micro intégré, micro filaire, AirPods…). Le bouton micro ne doit pas être rouge (coupé).

<figure class="tuto-shot" id="media-nc-obs-07-audio-mixer"><img src="/media/tutos/nc-obs-07-audio-mixer.jpg" alt="Mixeur audio d&#x27;OBS Studio : le son de l&#x27;iPhone arrive avec la NDI Source." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Le son arrive avec la NDI Source. Ajustez le décalage (Sync Offset) dans Advanced Audio Properties si besoin.</figcaption></figure>

Son en avance ou en retard sur l'image ? Dans le mixeur audio, ouvrez le menu de la source → **Advanced Audio Properties** et ajustez **Sync Offset**.

## Réglages conseillés

| Où | Réglage (OBS en anglais) | Conseillé |
|---|---|---|
| OBS → **Settings → Video** | **Base (Canvas) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Output (Scaled) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Common FPS Values** | Comme le téléphone : 30, ou 25 sous un éclairage 50 Hz |
| NDI Source → **Properties** | **Source name** | Votre téléphone |
| NDI Source → **Properties** | **Bandwidth** | La meilleure qualité (par défaut) |
| NDI Source → **Properties** | **Latency mode** | **Normal (safe)** ; n'essayez un mode plus bas que si l'image reste fluide |

<figure class="tuto-shot" id="media-obs-08-video-settings"><img src="/media/tutos/obs-08-video-settings.jpg" alt="Réglages d&#x27;OBS Studio, onglet Video : canevas et sortie en 1920x1080, images par seconde identiques au téléphone." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Réglez OBS sur la même cadence que le téléphone (30 i/s, ou 25 i/s sous un éclairage 50 Hz).</figcaption></figure>


## Délai et fluidité

- NDI donne le **délai le plus faible** des trois sorties de l'app, à condition que le réseau suive.
- Regardez la **pastille réseau** de l'app : vert = OK, orange = limite, rouge = saturé. En rouge, touchez le bandeau **Passer en 720p**.
- La stabilisation ajoute un peu de délai : désactivez-la pour le délai le plus court.
- Plusieurs récepteurs (OBS sur deux ordinateurs…) reçoivent chacun leur copie NDI : le débit s'additionne.

## Dépannage

**Le téléphone n'apparaît pas dans Source name**

1. Le live est-il lancé ? Le téléphone n'existe sur le réseau que pendant le live.
2. iPhone : **Réglages → Confidentialité et sécurité → Réseau local** → activez NDI Camera.
3. Même réseau et même sous-réseau ? Les Wi-Fi invités, d'hôtel, de bureau ou d'école utilisent souvent l'**isolation des clients** (isolation AP) : les appareils ne se voient pas. Utilisez votre propre box ou le partage de connexion du téléphone.
4. Pare-feu :
   - **Windows** : quand Windows le demande, autorisez OBS (ou vMix) sur les **réseaux privés**, et réglez votre connexion Wi-Fi ou Ethernet en **Privé**, pas en Public. Les pare-feu d'antivirus peuvent aussi bloquer NDI.
   - **Mac** : **Réglages Système → Réseau → Coupe-feu** : autorisez les connexions entrantes pour OBS. **Réglages Système → Confidentialité et sécurité → Réseau local** : autorisez OBS.
5. VPN : coupez-le sur l'ordinateur et sur le téléphone.
6. **Test rapide** : ouvrez `http://IP-DU-TÉLÉPHONE:8080` dans un navigateur de l'ordinateur (le lien est dans **Pages navigateur**, dans les réglages de l'app). Si la page s'affiche, le réseau va bien : la découverte NDI (**mDNS**) est bloquée, ou DistroAV/le NDI Runtime manque. Autorisez le multicast/mDNS dans la box, ou ajoutez l'adresse IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools](https://ndi.video/tools/) gratuits), puis redémarrez OBS.
7. Toujours rien : redémarrez l'app et OBS. Plus de pistes dans le [guide de dépannage de DistroAV](https://github.com/DistroAV/DistroAV/wiki/2.-Troubleshooting) (en anglais).

**L'image saccade ou se fige**

- Passez en **720p**, rapprochez-vous de la box, utilisez le Wi-Fi **5 GHz**, branchez l'ordinateur en câble, ou un **adaptateur Ethernet USB-C** sur le téléphone.
- Alignez les cadences (téléphone et OBS : tous deux à 30 ou tous deux à 25).
- Un téléphone chaud ralentit : branchez-le, retirez la coque.

**Pas de son**

- Le bouton micro de l'app n'est pas rouge ; l'app a accès au micro.
- La source n'est pas coupée dans le **mixeur audio** d'OBS.
- Les AirPods sont connectés au téléphone, pas à l'ordinateur.

Liste complète : [Dépannage](/fr/ndi-camera/troubleshooting/).

---

NDI® est une marque déposée de Vizrt NDI AB.
