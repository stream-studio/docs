---
title: "Tuto : partager l'écran du téléphone dans OBS Studio avec NDI®"
description: "Pas à pas : installer DistroAV, lancer le partage avec ScreenShare (iPhone, iPad) ou NDI ScreenShare (Android), ajouter la NDI Source dans OBS et la placer."
sidebar:
  label: "Tuto : OBS + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tuto : partager l'écran du téléphone dans OBS Studio avec NDI®\",\"description\":\"Pas à pas : installer DistroAV, lancer le partage avec ScreenShare (iPhone, iPad) ou NDI ScreenShare (Android), ajouter la NDI Source dans OBS et la placer.\",\"inLanguage\":\"fr\",\"totalTime\":\"PT10M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"OBS Studio\"},{\"@type\":\"HowToTool\",\"name\":\"DistroAV\"},{\"@type\":\"HowToTool\",\"name\":\"NDI Runtime\"},{\"@type\":\"HowToTool\",\"name\":\"ScreenShare / NDI ScreenShare\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Installer DistroAV et le NDI Runtime\",\"text\":\"OBS Studio ne reçoit pas NDI® tout seul. À installer une fois : - OBS Studio 31.1.1 ou plus récent. - Le plugin gratuit DistroAV (ex-*obs-ndi*) et le NDI Runtime 6 dont il a besoin. Suivez le guide d'installation de DistroAV (en anglais) : - Windows : lancez l'installateur depuis les versions de DistroAV, ou dans un terminal : winget install --exact --id DistroAV.DistroAV. S'il manque le NDI Runtime, téléchargez-le sur ndi.link/NDIRedistV6. - Mac : installez le .pkg depuis les versions de DistroAV (ou avec Homebrew, voir le guide) et le NDI Runtime depuis ndi.link/NDIRedistV6Apple. - Redémarre\",\"image\":\"https://docs.stream.studio/media/tutos/obs-01-ndi-source-in-menu.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Lancer le partage sur le téléphone\",\"text\":\"- iPhone et iPad (ScreenShare) : choisissez la tuile Écran et touchez Démarrer. Dans la feuille iOS, choisissez ScreenShare, activez le micro si vous voulez envoyer votre voix, puis touchez Démarrer la diffusion. Pour Caméra, Photos ou PDF, touchez Lancer la caméra, Lancer les photos ou Lancer le PDF. - Android (NDI ScreenShare) : choisissez Écran dans la barre du bas, Portrait ou Paysage, puis touchez Démarrer la diffusion. La première fois, Son de vos apps : touchez Autoriser (ou Continuer sans le son), puis acceptez la demande de capture d'écran d'Android. Activez d'abord Ne pas déranger : \",\"image\":\"https://docs.stream.studio/media/tutos/ss-02-iphone-broadcast-sheet-fr.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"Ajouter la NDI Source et choisir le téléphone\",\"text\":\"Dans OBS, sous Sources, cliquez sur + → NDI Source, nommez-la (par exemple « Écran téléphone ») et cliquez sur OK. Dans Source name, choisissez : - iPhone et iPad : « VOTRE-APPAREIL (Screenshare) » - Android : « VOTRE-APPAREIL (Android Screen) » La première partie est le nom réseau de votre téléphone. Cliquez sur OK.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-obs-04-source-name.jpg\"},{\"@type\":\"HowToStep\",\"position\":4,\"name\":\"Placer l'image\",\"text\":\"Clic droit sur la source → Transform → Fit to screen. Un écran de téléphone en portrait est étroit : placez-le sur un côté de la scène, ou partagez en Paysage sur Android. Gardez une taille proche de la taille réelle plutôt que d'étirer l'image, sinon elle sera floue. Laissez la source dans la scène : c'est la même source NDI quoi que vous partagiez (Écran, Caméra, Photos, PDF), et l'image revient dès que vous relancez.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-obs-05-layout.jpg\"},{\"@type\":\"HowToStep\",\"position\":5,\"name\":\"Vérifier la connexion et le son\",\"text\":\"L'app affiche 1 dans Récepteurs NDI : OBS reçoit l'image. Le son arrive avec la source NDI : le son de vos apps (et votre voix sur iPhone si vous avez activé le micro ; le micro du téléphone avec la source Caméra). Vérifiez que la source n'est pas coupée dans le mixeur audio d'OBS. Photos et PDF n'envoient pas de son.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-07-receivers-fr.jpg\"}]}"
---

Ce tuto envoie l'**écran** de votre téléphone (ou sa caméra, des photos ou un PDF) dans **OBS Studio** comme source NDI®, en Wi-Fi, sans câble ni carte d'acquisition.

:::note[Vidéo du tuto]
La vidéo complète du tuto arrive bientôt.
<!-- YOUTUBE: youtube-ss-obs-fr (embed here when published) -->
:::

## Avant de commencer

- Le téléphone et l'ordinateur sont sur le **même réseau Wi-Fi** (idéalement en 5 GHz), ou l'ordinateur est branché en câble sur la même box. Pas de réseau invité, pas de données mobiles.
- iPhone et iPad : autorisez le **Réseau local** quand ScreenShare le demande.

## 1. Installer DistroAV et le NDI Runtime

OBS Studio ne reçoit pas NDI® tout seul. À installer une fois :

- **OBS Studio 31.1.1 ou plus récent**.
- Le plugin gratuit **DistroAV** (ex-*obs-ndi*) et le **NDI Runtime 6** dont il a besoin. Suivez le [guide d'installation de DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) (en anglais) :
  - **Windows** : lancez l'installateur depuis les [versions de DistroAV](https://github.com/DistroAV/DistroAV/releases), ou dans un terminal : `winget install --exact --id DistroAV.DistroAV`. S'il manque le NDI Runtime, téléchargez-le sur [ndi.link/NDIRedistV6](https://ndi.link/NDIRedistV6).
  - **Mac** : installez le `.pkg` depuis les [versions de DistroAV](https://github.com/DistroAV/DistroAV/releases) (ou avec Homebrew, voir le guide) et le NDI Runtime depuis [ndi.link/NDIRedistV6Apple](https://ndi.link/NDIRedistV6Apple).
- **Redémarrez OBS.** Sous **Sources**, cliquez sur **+** : la liste contient maintenant **NDI Source**.

<figure class="tuto-shot" id="media-obs-01-ndi-source-in-menu"><img src="/media/tutos/obs-01-ndi-source-in-menu.jpg" alt="OBS Studio : le menu + du dock Sources affiche NDI Source une fois DistroAV installé." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Après l&#x27;installation de DistroAV et le redémarrage d&#x27;OBS, NDI Source apparaît dans le menu +.</figcaption></figure>


## 2. Lancer le partage sur le téléphone

- **iPhone et iPad** (**ScreenShare**) : choisissez la tuile **Écran** et touchez **Démarrer**. Dans la feuille iOS, choisissez **ScreenShare**, activez le **micro** si vous voulez envoyer votre voix, puis touchez **Démarrer la diffusion**. Pour **Caméra**, **Photos** ou **PDF**, touchez **Lancer la caméra**, **Lancer les photos** ou **Lancer le PDF**.
- **Android** (**NDI ScreenShare**) : choisissez **Écran** dans la barre du bas, **Portrait** ou **Paysage**, puis touchez **Démarrer la diffusion**. La première fois, **Son de vos apps** : touchez **Autoriser** (ou **Continuer sans le son**), puis acceptez la demande de capture d'écran d'Android.

<figure class="tuto-shot" id="media-ss-02-iphone-broadcast-sheet"><img src="/media/tutos/ss-02-iphone-broadcast-sheet-fr.jpg" alt="Feuille de diffusion iOS : ScreenShare sélectionné, bouton micro et Démarrer la diffusion." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Sur iPhone et iPad, choisissez ScreenShare dans la feuille iOS, puis Démarrer la diffusion.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-02-android-start"><img src="/media/tutos/ss-02-android-start.jpg" alt="NDI ScreenShare sur Android : source Écran, Portrait ou Paysage, Démarrer la diffusion." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Sur Android, choisissez l&#x27;orientation, puis touchez Démarrer la diffusion.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-03-android-sound"><img src="/media/tutos/ss-03-android-sound.jpg" alt="NDI ScreenShare sur Android explique Son de vos apps avant la demande de capture d&#x27;écran." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Touchez Autoriser pour envoyer le son de vos apps, puis acceptez la demande de capture d&#x27;écran d&#x27;Android.</figcaption></figure>

Activez d'abord **Ne pas déranger** : les notifications à l'écran sont envoyées aussi.

## 3. Ajouter la NDI Source et choisir le téléphone

Dans OBS, sous **Sources**, cliquez sur **+** → **NDI Source**, nommez-la (par exemple « Écran téléphone ») et cliquez sur **OK**. Dans **Source name**, choisissez :

- iPhone et iPad : « VOTRE-APPAREIL (Screenshare) »
- Android : « VOTRE-APPAREIL (Android Screen) »

La première partie est le nom réseau de votre téléphone. Cliquez sur **OK**.

<figure class="tuto-loop" id="media-ss-obs-loop-select-source"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/ss-obs-loop-select-source.jpg" width="1280" height="720" aria-label="Animation : ajouter une NDI Source dans OBS et choisir la source Screenshare du téléphone ; l&#x27;écran du téléphone apparaît." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/ss-obs-loop-select-source.webm" type="video/webm" /><source src="/media/tutos/ss-obs-loop-select-source.mp4" type="video/mp4" /></video><figcaption>Animation · ajouter une NDI Source dans OBS et choisir la source Screenshare du téléphone ; l&#x27;écran du téléphone apparaît.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-obs-04-source-name"><img src="/media/tutos/ss-obs-04-source-name.jpg" alt="Propriétés de la NDI Source dans OBS Studio : la source « (Screenshare) » du téléphone sélectionnée." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>iPhone/iPad : « APPAREIL (Screenshare) ». Android : « APPAREIL (Android Screen) ».</figcaption></figure>


## 4. Placer l'image

Clic droit sur la source → **Transform → Fit to screen**. Un écran de téléphone en portrait est étroit : placez-le sur un côté de la scène, ou partagez en **Paysage** sur Android. Gardez une taille proche de la taille réelle plutôt que d'étirer l'image, sinon elle sera floue.

<figure class="tuto-shot" id="media-ss-obs-05-layout"><img src="/media/tutos/ss-obs-05-layout.jpg" alt="Scène OBS Studio avec l&#x27;écran du téléphone en portrait placé à droite." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Un écran de téléphone en portrait est étroit : placez-le sur un côté, ou partagez en Paysage sur Android.</figcaption></figure>

Laissez la source dans la scène : c'est la **même source NDI** quoi que vous partagiez (Écran, Caméra, Photos, PDF), et l'image revient dès que vous relancez.

## 5. Vérifier la connexion et le son

L'app affiche **1** dans **Récepteurs NDI** : OBS reçoit l'image.

<figure class="tuto-shot" id="media-ss-07-receivers"><img src="/media/tutos/ss-07-receivers-fr.jpg" alt="ScreenShare en direct : un récepteur NDI connecté." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>L&#x27;app compte les récepteurs NDI : 1 signifie que votre logiciel reçoit l&#x27;image.</figcaption></figure>

Le son arrive avec la source NDI : le son de vos apps (et votre voix sur iPhone si vous avez activé le micro ; le micro du téléphone avec la source Caméra). Vérifiez que la source n'est pas coupée dans le **mixeur audio** d'OBS. Photos et PDF n'envoient pas de son.

## Réglages conseillés

| Où | Réglage (OBS en anglais) | Conseillé |
|---|---|---|
| OBS → **Settings → Video** | **Base (Canvas) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Output (Scaled) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Common FPS Values** | Comme le téléphone : 30, ou 25 sous un éclairage 50 Hz |
| NDI Source → **Properties** | **Source name** | Votre téléphone |
| NDI Source → **Properties** | **Bandwidth** | La meilleure qualité (par défaut) |
| NDI Source → **Properties** | **Latency mode** | **Normal (safe)** ; n'essayez un mode plus bas que si l'image reste fluide |

Photos et PDF sont envoyés en 1080p : un canevas 1920x1080 les affiche en pleine qualité.

<figure class="tuto-shot" id="media-obs-08-video-settings"><img src="/media/tutos/obs-08-video-settings.jpg" alt="Réglages d&#x27;OBS Studio, onglet Video : canevas et sortie en 1920x1080, images par seconde identiques au téléphone." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Réglez OBS sur la même cadence que le téléphone (30 i/s, ou 25 i/s sous un éclairage 50 Hz).</figcaption></figure>


## Délai et fluidité

- Wi-Fi **5 GHz** près de la box, et l'ordinateur en câble : seul le téléphone utilise alors le Wi-Fi.
- Évitez le trafic lourd sur le même Wi-Fi (téléchargements, sauvegardes, visios).
- Gardez le téléphone branché et au frais.
- Photos et PDF demandent bien moins de débit que l'écran ou la caméra.
- Android sur un réseau faible : le [Web Viewer](/fr/ndi-screenshare/web-viewer/) dans une source Navigateur d'OBS est plus léger que NDI.

## Dépannage

**La source n'est pas dans Source name**

1. Le partage est lancé (l'app affiche **EN DIRECT** sur iPhone/iPad, le chrono sur Android).
2. iPhone et iPad : **Réglages → Confidentialité et sécurité → Réseau local** → activez **ScreenShare**.
3. Même Wi-Fi, même sous-réseau, pas de réseau invité ni d'**isolation des clients**, pas de VPN.
4. Pare-feu :
   - **Windows** : quand Windows le demande, autorisez OBS (ou vMix) sur les **réseaux privés**, et réglez votre connexion Wi-Fi ou Ethernet en **Privé**, pas en Public. Les pare-feu d'antivirus peuvent aussi bloquer NDI.
   - **Mac** : **Réglages Système → Réseau → Coupe-feu** : autorisez les connexions entrantes pour OBS. **Réglages Système → Confidentialité et sécurité → Réseau local** : autorisez OBS.
5. DistroAV **et** le NDI Runtime sont installés (sinon pas de **NDI Source** dans OBS).
6. Découverte bloquée (**mDNS**/multicast) : autorisez le multicast ou mDNS dans la box, ou ajoutez l'adresse IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools](https://ndi.video/tools/) gratuits), puis redémarrez OBS. Test rapide sur Android : ouvrez le lien Web Viewer sur l'ordinateur ; s'il s'affiche, le réseau va bien.

**Image noire** : les apps qui protègent leurs vidéos envoient du noir (protection anticopie). Sur iPhone, vérifiez que **ScreenShare** était choisi dans la feuille iOS.

**Pas de son** : sur iPhone, activez le micro dans la feuille iOS pour votre voix ; sur Android, autorisez le micro pour NDI ScreenShare (**Paramètres → Applications → NDI ScreenShare → Autorisations**) et relancez la diffusion ; dans OBS, réactivez le son de la source.

Liste complète : [Dépannage](/fr/ndi-screenshare/troubleshooting/).

---

NDI® est une marque déposée de Vizrt NDI AB.
