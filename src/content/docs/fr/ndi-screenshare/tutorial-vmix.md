---
title: "Tuto : partager l'écran du téléphone dans vMix"
description: "Pas à pas : ajouter l'écran, la caméra, des photos ou un PDF du téléphone comme input NDI® dans vMix. Rien à installer sur le PC."
sidebar:
  label: "Tuto : vMix + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tuto : partager l'écran du téléphone dans vMix\",\"description\":\"Pas à pas : ajouter l'écran, la caméra, des photos ou un PDF du téléphone comme input NDI® dans vMix. Rien à installer sur le PC.\",\"inLanguage\":\"fr\",\"totalTime\":\"PT5M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"vMix\"},{\"@type\":\"HowToTool\",\"name\":\"ScreenShare / NDI ScreenShare\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Lancer le partage sur le téléphone\",\"text\":\"- iPhone et iPad (ScreenShare) : choisissez la tuile Écran et touchez Démarrer. Dans la feuille iOS, choisissez ScreenShare, activez le micro si vous voulez envoyer votre voix, puis touchez Démarrer la diffusion. Pour Caméra, Photos ou PDF, touchez Lancer la caméra, Lancer les photos ou Lancer le PDF. - Android (NDI ScreenShare) : choisissez Écran dans la barre du bas, Portrait ou Paysage, puis touchez Démarrer la diffusion. La première fois, Son de vos apps : touchez Autoriser (ou Continuer sans le son), puis acceptez la demande de capture d'écran d'Android.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-02-iphone-broadcast-sheet-fr.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Ajouter l'input NDI\",\"text\":\"1. Dans vMix, cliquez sur Add Input en bas à gauche. 2. Ouvrez l'onglet NDI / Desktop Capture. 3. Choisissez « VOTRE-APPAREIL (Screenshare) » (iPhone, iPad) ou « VOTRE-APPAREIL (Android Screen) » (Android) et cliquez sur OK. Référence : aide NDI de vMix (en anglais).\",\"image\":\"https://docs.stream.studio/media/tutos/ss-vmix-03-ndi-tab.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"Un seul input pour toutes les sources\",\"text\":\"L'input affiche l'image et le son. Passez d'Écran à Caméra, Photos ou PDF dans l'app : vMix garde le même input. L'app affiche 1 dans Récepteurs NDI.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-vmix-04-input.jpg\"}]}"
---

vMix reçoit NDI® nativement. Ce tuto ajoute l'écran du téléphone, partagé avec **ScreenShare** (iPhone, iPad) ou **NDI ScreenShare** (Android), comme input vMix.

:::note[Vidéo du tuto]
La vidéo complète du tuto arrive bientôt.
<!-- YOUTUBE: youtube-ss-vmix-fr (embed here when published) -->
:::

## Avant de commencer

- Le téléphone et le PC sont sur le **même réseau** (même Wi-Fi, idéalement 5 GHz ; le PC peut être en câble sur la même box).
- Quand Windows le demande, autorisez vMix sur les **réseaux privés**.

## 1. Lancer le partage sur le téléphone

- **iPhone et iPad** (**ScreenShare**) : choisissez la tuile **Écran** et touchez **Démarrer**. Dans la feuille iOS, choisissez **ScreenShare**, activez le **micro** si vous voulez envoyer votre voix, puis touchez **Démarrer la diffusion**. Pour **Caméra**, **Photos** ou **PDF**, touchez **Lancer la caméra**, **Lancer les photos** ou **Lancer le PDF**.
- **Android** (**NDI ScreenShare**) : choisissez **Écran** dans la barre du bas, **Portrait** ou **Paysage**, puis touchez **Démarrer la diffusion**. La première fois, **Son de vos apps** : touchez **Autoriser** (ou **Continuer sans le son**), puis acceptez la demande de capture d'écran d'Android.

<figure class="tuto-shot" id="media-ss-02-iphone-broadcast-sheet"><img src="/media/tutos/ss-02-iphone-broadcast-sheet-fr.jpg" alt="Feuille de diffusion iOS : ScreenShare sélectionné, bouton micro et Démarrer la diffusion." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Sur iPhone et iPad, choisissez ScreenShare dans la feuille iOS, puis Démarrer la diffusion.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-02-android-start"><img src="/media/tutos/ss-02-android-start.jpg" alt="NDI ScreenShare sur Android : source Écran, Portrait ou Paysage, Démarrer la diffusion." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Sur Android, choisissez l&#x27;orientation, puis touchez Démarrer la diffusion.</figcaption></figure>


## 2. Ajouter l'input NDI

1. Dans vMix, cliquez sur **Add Input** en bas à gauche.
2. Ouvrez l'onglet **NDI / Desktop Capture**.
3. Choisissez « VOTRE-APPAREIL (Screenshare) » (iPhone, iPad) ou « VOTRE-APPAREIL (Android Screen) » (Android) et cliquez sur **OK**.

<figure class="tuto-loop" id="media-ss-vmix-loop-add-input"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/ss-vmix-loop-add-input.jpg" width="1280" height="720" aria-label="Animation : ajouter l&#x27;écran du téléphone comme input NDI dans vMix." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/ss-vmix-loop-add-input.webm" type="video/webm" /><source src="/media/tutos/ss-vmix-loop-add-input.mp4" type="video/mp4" /></video><figcaption>Animation · ajouter l&#x27;écran du téléphone comme input NDI dans vMix.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-vmix-03-ndi-tab"><img src="/media/tutos/ss-vmix-03-ndi-tab.jpg" alt="Sélection d&#x27;input vMix, onglet NDI / Desktop Capture, avec la source écran du téléphone sélectionnée." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Choisissez « APPAREIL (Screenshare) » (iPhone/iPad) ou « APPAREIL (Android Screen) ».</figcaption></figure>

Référence : [aide NDI de vMix](https://www.vmix.com/help28/NDINetworkDeviceInterface.html) (en anglais).

## 3. Un seul input pour toutes les sources

L'input affiche l'image et le son. Passez d'**Écran** à **Caméra**, **Photos** ou **PDF** dans l'app : vMix garde le **même input**. L'app affiche **1** dans **Récepteurs NDI**.

<figure class="tuto-shot" id="media-ss-vmix-04-input"><img src="/media/tutos/ss-vmix-04-input.jpg" alt="vMix avec l&#x27;input du téléphone en Preview qui affiche une page PDF envoyée par ScreenShare." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>La source NDI reste la même quoi que vous partagiez : Écran, Caméra, Photos ou PDF.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-07-receivers"><img src="/media/tutos/ss-07-receivers-fr.jpg" alt="ScreenShare en direct : un récepteur NDI connecté." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>L&#x27;app compte les récepteurs NDI : 1 signifie que votre logiciel reçoit l&#x27;image.</figcaption></figure>


## Réglages conseillés

| Où | Réglage | Conseillé |
|---|---|---|
| Téléphone | **Ne pas déranger** | Activé avant le direct |
| App Android | **Portrait / Paysage** | Paysage pour une image pleine largeur |
| Input NDI vMix | **Low Bandwidth Mode** | Décoché, sauf réseau faible |
| Input NDI vMix | **Increase Buffer Size** | Décoché ; coché si le Wi-Fi est instable (environ 5 images de délai en plus) |

## Délai et fluidité

- Wi-Fi 5 GHz, PC en câble sur la box, téléphone branché et au frais.
- Photos et PDF demandent bien moins de débit que l'écran ou la caméra.
- Android sur un réseau faible : un input **Web Browser** de vMix avec le lien [Web Viewer](/fr/ndi-screenshare/web-viewer/) est plus léger.

## Dépannage

**Aucune source dans NDI / Desktop Capture** : partage lancé ; même Wi-Fi sans isolation des clients ni VPN ; iPhone/iPad : **Réseau local** autorisé pour ScreenShare ; vMix autorisé sur les **réseaux privés** et réseau réglé en **Privé** ; si la découverte (mDNS) est bloquée, ajoutez l'IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools](https://ndi.video/tools/)) et redémarrez vMix.

**Saccades** : 5 GHz ou câble, **Increase Buffer Size**, moins de trafic sur le Wi-Fi.

**Pas de son** : l'audio de l'input est activé dans vMix ; voir les vérifications du son dans [Dépannage](/fr/ndi-screenshare/troubleshooting/#pas-de-son).

---

NDI® est une marque déposée de Vizrt NDI AB.
