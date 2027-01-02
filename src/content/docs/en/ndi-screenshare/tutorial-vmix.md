---
title: "Tutorial: share your phone screen in vMix"
description: "Step by step: add your phone's screen, camera, photos or PDF as an NDI® input in vMix. Nothing to install on the PC."
sidebar:
  label: "Tutorial: vMix + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tutorial: share your phone screen in vMix\",\"description\":\"Step by step: add your phone's screen, camera, photos or PDF as an NDI® input in vMix. Nothing to install on the PC.\",\"inLanguage\":\"en\",\"totalTime\":\"PT5M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"vMix\"},{\"@type\":\"HowToTool\",\"name\":\"ScreenShare / NDI ScreenShare\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Start sharing on the phone\",\"text\":\"- iPhone and iPad (ScreenShare): choose the Screen tile and tap Start. In the iOS sheet, choose ScreenShare, turn the microphone on if you want to send your voice, then tap Start Broadcast. For Camera, Photos or PDF, tap Start Camera, Start Photos or Start PDF. - Android (NDI ScreenShare): choose Screen in the bottom bar, Portrait or Landscape, then tap Start Streaming. The first time, Sound of your apps: tap Allow (or Continue without sound), then accept Android's screen capture prompt.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-02-iphone-broadcast-sheet.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Add the NDI input\",\"text\":\"1. In vMix, click Add Input at the bottom left. 2. Open the NDI / Desktop Capture tab. 3. Select « YOUR-DEVICE (Screenshare) » (iPhone, iPad) or « YOUR-DEVICE (Android Screen) » (Android) and click OK. Reference: vMix NDI help.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-vmix-03-ndi-tab.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"One input for all sources\",\"text\":\"The input shows the picture and the sound. Switch from Screen to Camera, Photos or PDF in the app: vMix keeps the same input. The app shows 1 in NDI receivers.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-vmix-04-input.jpg\"}]}"
---

vMix receives NDI® out of the box. This tutorial adds your phone's screen, shared with **ScreenShare** (iPhone, iPad) or **NDI ScreenShare** (Android), as a vMix input.

:::note[Video tutorial]
The full video tutorial is coming soon.
<!-- YOUTUBE: youtube-ss-vmix-en (embed here when published) -->
:::

## Before you start

- The phone and the PC are on the **same network** (same Wi-Fi, ideally 5 GHz; the PC can be wired to the same router).
- When Windows asks, allow vMix on **private networks**.

## 1. Start sharing on the phone

- **iPhone and iPad** (**ScreenShare**): choose the **Screen** tile and tap **Start**. In the iOS sheet, choose **ScreenShare**, turn the **microphone** on if you want to send your voice, then tap **Start Broadcast**. For **Camera**, **Photos** or **PDF**, tap **Start Camera**, **Start Photos** or **Start PDF**.
- **Android** (**NDI ScreenShare**): choose **Screen** in the bottom bar, **Portrait** or **Landscape**, then tap **Start Streaming**. The first time, **Sound of your apps**: tap **Allow** (or **Continue without sound**), then accept Android's screen capture prompt.

<figure class="tuto-shot" id="media-ss-02-iphone-broadcast-sheet"><img src="/media/tutos/ss-02-iphone-broadcast-sheet.jpg" alt="iOS broadcast sheet: ScreenShare selected, microphone button and Start Broadcast." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>On iPhone and iPad, choose ScreenShare in the iOS sheet, then Start Broadcast.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-02-android-start"><img src="/media/tutos/ss-02-android-start.jpg" alt="NDI ScreenShare on Android: Screen source, Portrait or Landscape, Start Streaming." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>On Android, choose the orientation, then tap Start Streaming.</figcaption></figure>


## 2. Add the NDI input

1. In vMix, click **Add Input** at the bottom left.
2. Open the **NDI / Desktop Capture** tab.
3. Select « YOUR-DEVICE (Screenshare) » (iPhone, iPad) or « YOUR-DEVICE (Android Screen) » (Android) and click **OK**.

<figure class="tuto-loop" id="media-ss-vmix-loop-add-input"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/ss-vmix-loop-add-input.jpg" width="1280" height="720" aria-label="Animation: add the phone&#x27;s screen as an NDI input in vMix." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/ss-vmix-loop-add-input.webm" type="video/webm" /><source src="/media/tutos/ss-vmix-loop-add-input.mp4" type="video/mp4" /></video><figcaption>Animation · add the phone&#x27;s screen as an NDI input in vMix.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-vmix-03-ndi-tab"><img src="/media/tutos/ss-vmix-03-ndi-tab.jpg" alt="vMix Input Select, NDI / Desktop Capture tab, with the phone&#x27;s screen source selected." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Pick « DEVICE (Screenshare) » (iPhone/iPad) or « DEVICE (Android Screen) ».</figcaption></figure>

Reference: [vMix NDI help](https://www.vmix.com/help28/NDINetworkDeviceInterface.html).

## 3. One input for all sources

The input shows the picture and the sound. Switch from **Screen** to **Camera**, **Photos** or **PDF** in the app: vMix keeps the **same input**. The app shows **1** in **NDI receivers**.

<figure class="tuto-shot" id="media-ss-vmix-04-input"><img src="/media/tutos/ss-vmix-04-input.jpg" alt="vMix with the phone input in Preview showing a PDF page sent by ScreenShare." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>The NDI source stays the same whatever you share: Screen, Camera, Photos or PDF.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-07-receivers"><img src="/media/tutos/ss-07-receivers.jpg" alt="ScreenShare while live: one NDI receiver connected." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>The app counts the NDI receivers: 1 means your software receives the picture.</figcaption></figure>


## Recommended settings

| Where | Setting | Recommended |
|---|---|---|
| Phone | **Do Not Disturb** | On before going live |
| Android app | **Portrait / Landscape** | Landscape for a full-width picture |
| vMix NDI input | **Low Bandwidth Mode** | Off, unless the network is weak |
| vMix NDI input | **Increase Buffer Size** | Off; on if the Wi-Fi is unstable (about 5 frames more delay) |

## Delay and smoothness

- 5 GHz Wi-Fi, PC wired to the router, phone plugged in and cool.
- Photos and PDF need much less bandwidth than the screen or the camera.
- Android on a weak network: a vMix **Web Browser** input with the [Web Viewer](/en/ndi-screenshare/web-viewer/) link is lighter.

## Troubleshooting

**No source in NDI / Desktop Capture**: sharing started; same Wi-Fi without client isolation or VPN; iPhone/iPad **Local Network** allowed for ScreenShare; vMix allowed on **private networks** and the network set as **Private**; if discovery (mDNS) is blocked, add the phone's IP in **NDI Access Manager → Remote Sources** ([NDI Tools](https://ndi.video/tools/)) and restart vMix.

**Stutter**: 5 GHz or cable, **Increase Buffer Size**, less traffic on the Wi-Fi.

**No sound**: the input's audio is on in vMix; see the sound checks in [Troubleshooting](/en/ndi-screenshare/troubleshooting/#no-sound).

---

NDI® is a registered trademark of Vizrt NDI AB.
