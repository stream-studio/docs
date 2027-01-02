---
title: "Tuto : NDI Camera dans vMix"
description: "Pas à pas : ajouter votre iPhone ou téléphone Android comme input NDI® dans vMix, utiliser le tally, et régler une source absente ou une image saccadée."
sidebar:
  label: "Tuto : vMix + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tuto : NDI Camera dans vMix\",\"description\":\"Pas à pas : ajouter votre iPhone ou téléphone Android comme input NDI® dans vMix, utiliser le tally, et régler une source absente ou une image saccadée.\",\"inLanguage\":\"fr\",\"totalTime\":\"PT5M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"vMix\"},{\"@type\":\"HowToTool\",\"name\":\"Stream Studio NDI Camera\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Nommer le téléphone et choisir la qualité\",\"text\":\"Ouvrez Stream Studio NDI Camera. Réglez le Nom de l'appareil (iPhone et Android : Réglages), par exemple « Cam 1 – Animateur » : c'est le nom que vMix affiche. Commencez en 720p · recommandé, à 25 i/s (pays en 50 Hz) ou 30 i/s (pays en 60 Hz), comme votre projet vMix.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-02-settings-iphone-fr.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Lancer le live\",\"text\":\"Touchez Live (iPhone) ou Lancer le live (Android). Le badge affiche LIVE et le nom de votre caméra.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-03-live-iphone-fr.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"Ajouter l'input NDI dans vMix\",\"text\":\"1. Cliquez sur Add Input en bas à gauche. 2. Ouvrez l'onglet NDI / Desktop Capture. Les sources NDI du réseau apparaissent automatiquement avec une vignette, classées par nom d'appareil. 3. Choisissez votre téléphone, par exemple « IPHONE (Cam 1 – Animateur) », et cliquez sur OK. L'input apparaît avec l'image et le son. Pour changer la source d'un input plus tard, faites un clic droit dessus. Référence : aide NDI de vMix (en anglais).\",\"image\":\"https://docs.stream.studio/media/tutos/nc-vmix-04-add-input.jpg\"},{\"@type\":\"HowToStep\",\"position\":4,\"name\":\"Utiliser le tally\",\"text\":\"vMix indique au téléphone quand il est à l'antenne : - input en Preview → bordure verte sur le téléphone ; - input au Program → bordure rouge et À l'antenne dans le badge. La personne filmée sait quand elle est en direct, pratique en multicam.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-vmix-06-tally-program.jpg\"},{\"@type\":\"HowToStep\",\"position\":5,\"name\":\"Son et réglages de l'input\",\"text\":\"- L'input NDI transporte le son du téléphone : vérifiez que l'audio de l'input est activé dans le mixeur audio de vMix. Choisissez le micro dans le panneau Audio de l'app. Si le niveau est trop fort, les Audio Settings de l'input proposent un -20dB Pad. - L'input NDI de vMix propose Low Bandwidth Mode (plus léger, qualité moindre) et Increase Buffer Size (plus fluide sur un Wi-Fi instable, environ 5 images de délai en plus). Laissez-les décochées sauf besoin.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-vmix-07-input-settings.jpg\"}]}"
---

vMix reçoit NDI® nativement : **rien à installer** sur l'ordinateur. Ce tuto ajoute **Stream Studio NDI Camera** (iPhone ou Android) comme input vMix, avec le tally sur le téléphone.

:::note[Vidéo du tuto]
La vidéo complète du tuto arrive bientôt.
<!-- YOUTUBE: youtube-nc-vmix-fr (embed here when published) -->
:::

## Avant de commencer

- Le téléphone et l'ordinateur sont sur le **même réseau** : même Wi-Fi, idéalement en **5 GHz** (ou Wi-Fi 6), ou l'ordinateur branché en câble sur la même box. Pas de réseau invité, pas de données mobiles.
- NDI® est gourmand : environ **45 Mbit/s en 720p**, **100 Mbit/s en 1080p** et **400 Mbit/s en 4K**, par récepteur. Commencez en **720p**.
- vMix fonctionne sous **Windows**. Quand Windows le demande, autorisez vMix sur les **réseaux privés**.

## 1. Nommer le téléphone et choisir la qualité

Ouvrez **Stream Studio NDI Camera**. Réglez le **Nom de l'appareil** (iPhone et Android : **Réglages**), par exemple « Cam 1 – Animateur » : c'est le nom que vMix affiche. Commencez en **720p · recommandé**, à **25 i/s** (pays en 50 Hz) ou **30 i/s** (pays en 60 Hz), comme votre projet vMix.

<figure class="tuto-shot" id="media-nc-02-settings-iphone"><img src="/media/tutos/nc-02-settings-iphone-fr.jpg" alt="NDI Camera sur iPhone, Réglages : Nom de l&#x27;appareil, Résolution 720p et Images par seconde." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Donnez un nom clair au téléphone : c&#x27;est ce nom que vous choisirez dans votre logiciel.</figcaption></figure>


## 2. Lancer le live

Touchez **Live** (iPhone) ou **Lancer le live** (Android). Le badge affiche **LIVE** et le nom de votre caméra.

<figure class="tuto-shot" id="media-nc-03-live-iphone"><img src="/media/tutos/nc-03-live-iphone-fr.jpg" alt="NDI Camera sur iPhone pendant le live : le badge LIVE affiche le nom de la caméra." width="1600" height="740" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Touchez Live : l&#x27;ordinateur ne voit le téléphone que pendant le live.</figcaption></figure>


## 3. Ajouter l'input NDI dans vMix

1. Cliquez sur **Add Input** en bas à gauche.
2. Ouvrez l'onglet **NDI / Desktop Capture**. Les sources NDI du réseau apparaissent automatiquement avec une vignette, classées par nom d'appareil.
3. Choisissez votre téléphone, par exemple « IPHONE (Cam 1 – Animateur) », et cliquez sur **OK**. L'input apparaît avec l'image et le son.

<figure class="tuto-shot" id="media-nc-vmix-04-add-input"><img src="/media/tutos/nc-vmix-04-add-input.jpg" alt="Fenêtre principale de vMix : le bouton Add Input en bas à gauche." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Cliquez sur Add Input en bas à gauche.</figcaption></figure>

<figure class="tuto-loop" id="media-nc-vmix-loop-add-input"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/nc-vmix-loop-add-input.jpg" width="1280" height="720" aria-label="Animation : Add Input, onglet NDI / Desktop Capture, choisir le téléphone, OK, l&#x27;input apparaît." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/nc-vmix-loop-add-input.webm" type="video/webm" /><source src="/media/tutos/nc-vmix-loop-add-input.mp4" type="video/mp4" /></video><figcaption>Animation · Add Input, onglet NDI / Desktop Capture, choisir le téléphone, OK, l&#x27;input apparaît.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-vmix-05-ndi-tab"><img src="/media/tutos/nc-vmix-05-ndi-tab.jpg" alt="Fenêtre de sélection d&#x27;input de vMix, onglet NDI / Desktop Capture, avec le téléphone sélectionné." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Les sources NDI apparaissent automatiquement avec une vignette, classées par nom d&#x27;appareil.</figcaption></figure>

Pour changer la source d'un input plus tard, faites un clic droit dessus. Référence : [aide NDI de vMix](https://www.vmix.com/help28/NDINetworkDeviceInterface.html) (en anglais).

## 4. Utiliser le tally

vMix indique au téléphone quand il est à l'antenne :

- input en **Preview** → **bordure verte** sur le téléphone ;
- input au **Program** → **bordure rouge** et **À l'antenne** dans le badge.

La personne filmée sait quand elle est en direct, pratique en [multicam](/fr/ndi-camera/multicam/).

<figure class="tuto-shot" id="media-nc-vmix-06-tally-program"><img src="/media/tutos/nc-vmix-06-tally-program.jpg" alt="vMix : l&#x27;input du téléphone est au Program (rouge)." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Mettez l&#x27;input en Preview (vert) ou au Program (rouge) : le téléphone affiche la même couleur.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-06-tally-iphone"><img src="/media/tutos/nc-06-tally-iphone-fr.jpg" alt="NDI Camera sur iPhone avec la bordure rouge du tally et À l&#x27;antenne dans le badge." width="1600" height="740" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Bordure rouge : vous êtes à l&#x27;antenne. Bordure verte : vous êtes en aperçu.</figcaption></figure>


## 5. Son et réglages de l'input

- L'input NDI transporte le son du téléphone : vérifiez que l'audio de l'input est activé dans le mixeur audio de vMix. Choisissez le micro dans le panneau **Audio** de l'app. Si le niveau est trop fort, les **Audio Settings** de l'input proposent un **-20dB Pad**.
- L'input NDI de vMix propose **Low Bandwidth Mode** (plus léger, qualité moindre) et **Increase Buffer Size** (plus fluide sur un Wi-Fi instable, environ 5 images de délai en plus). Laissez-les décochées sauf besoin.

<figure class="tuto-shot" id="media-nc-vmix-07-input-settings"><img src="/media/tutos/nc-vmix-07-input-settings.jpg" alt="Réglages de l&#x27;input NDI dans vMix : Low Bandwidth Mode et Increase Buffer Size." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Laissez-les décochées par défaut. Sur un Wi-Fi instable, Increase Buffer Size ajoute environ 5 images de délai mais lisse l&#x27;image.</figcaption></figure>


## Réglages conseillés

| Où | Réglage | Conseillé |
|---|---|---|
| App | **Résolution** | **720p · recommandé** ; 1080p en Wi-Fi 5 GHz rapide ou en câble |
| App | **Images par seconde** | Comme le projet vMix (25 ou 30, 50 ou 60) |
| App | **Nom de l'appareil** | Un nom clair par téléphone |
| Input NDI vMix | **Low Bandwidth Mode** | Décoché (coché seulement pour un aperçu ou un réseau faible) |
| Input NDI vMix | **Increase Buffer Size** | Décoché ; coché si le Wi-Fi est instable |

## Délai et fluidité

- NDI est la sortie la plus rapide de l'app. **Increase Buffer Size** échange environ 5 images de délai contre de la fluidité.
- La pastille réseau de l'app passe à l'orange ou au rouge quand le réseau ne suit pas : passez en 720p ou en câble.
- Chaque récepteur NDI (vMix plus un moniteur, par exemple) reçoit sa propre copie : le débit s'additionne.

## Dépannage

**Le téléphone n'est pas dans la liste NDI / Desktop Capture**

1. Le live est lancé (badge **LIVE**).
2. iPhone : **Réseau local** autorisé pour NDI Camera dans **Réglages → Confidentialité et sécurité**.
3. Même réseau, pas de Wi-Fi invité ni d'isolation des clients, pas de VPN.
4. Pare-feu Windows : vMix autorisé sur les **réseaux privés**, et le réseau réglé en **Privé**. Les pare-feu d'antivirus peuvent aussi bloquer NDI.
5. Test rapide : ouvrez `http://IP-DU-TÉLÉPHONE:8080` dans un navigateur du PC. Si la page s'affiche, la découverte NDI (mDNS) est bloquée : autorisez le multicast dans la box, ou ajoutez l'IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools](https://ndi.video/tools/) gratuits), puis redémarrez vMix.
6. Pas de NDI du tout ? vMix peut afficher le téléphone avec un input **Web Browser** et `http://IP-DU-TÉLÉPHONE:8080` (sans tally, beaucoup moins de débit).

**L'image saccade** : passez en 720p, Wi-Fi 5 GHz ou câble, essayez **Increase Buffer Size**, alignez la cadence sur le projet.

**Pas de son** : l'audio de l'input est activé dans vMix, le micro de l'app n'est pas coupé.

Liste complète : [Dépannage](/fr/ndi-camera/troubleshooting/).

---

NDI® est une marque déposée de Vizrt NDI AB.
