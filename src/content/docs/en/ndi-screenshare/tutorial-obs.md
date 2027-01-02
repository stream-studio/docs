---
title: "Tutorial: share your phone screen in OBS Studio with NDI®"
description: "Step by step: install DistroAV, start sharing with ScreenShare (iPhone, iPad) or NDI ScreenShare (Android), add the NDI Source in OBS and lay it out."
sidebar:
  label: "Tutorial: OBS + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tutorial: share your phone screen in OBS Studio with NDI®\",\"description\":\"Step by step: install DistroAV, start sharing with ScreenShare (iPhone, iPad) or NDI ScreenShare (Android), add the NDI Source in OBS and lay it out.\",\"inLanguage\":\"en\",\"totalTime\":\"PT10M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"OBS Studio\"},{\"@type\":\"HowToTool\",\"name\":\"DistroAV\"},{\"@type\":\"HowToTool\",\"name\":\"NDI Runtime\"},{\"@type\":\"HowToTool\",\"name\":\"ScreenShare / NDI ScreenShare\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Install DistroAV and the NDI Runtime\",\"text\":\"OBS Studio doesn't receive NDI® on its own. Install, once: - OBS Studio 31.1.1 or later. - The free DistroAV plugin (formerly *obs-ndi*) and the NDI Runtime 6 it needs. Follow the DistroAV installation guide: - Windows: run the installer from the DistroAV releases, or in a terminal: winget install --exact --id DistroAV.DistroAV. If the NDI Runtime is missing, get it from ndi.link/NDIRedistV6. - Mac: install the .pkg from the DistroAV releases (or with Homebrew, see the guide) and the NDI Runtime from ndi.link/NDIRedistV6Apple. - Restart OBS. Under Sources, click +: the list now includes NDI So\",\"image\":\"https://docs.stream.studio/media/tutos/obs-01-ndi-source-in-menu.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Start sharing on the phone\",\"text\":\"- iPhone and iPad (ScreenShare): choose the Screen tile and tap Start. In the iOS sheet, choose ScreenShare, turn the microphone on if you want to send your voice, then tap Start Broadcast. For Camera, Photos or PDF, tap Start Camera, Start Photos or Start PDF. - Android (NDI ScreenShare): choose Screen in the bottom bar, Portrait or Landscape, then tap Start Streaming. The first time, Sound of your apps: tap Allow (or Continue without sound), then accept Android's screen capture prompt. Turn on Do Not Disturb first: notifications on the screen are sent too.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-02-iphone-broadcast-sheet.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"Add the NDI Source and pick the phone\",\"text\":\"In OBS, under Sources, click + → NDI Source, name it (for example « Phone screen ») and click OK. In Source name, pick: - iPhone and iPad: « YOUR-DEVICE (Screenshare) » - Android: « YOUR-DEVICE (Android Screen) » The first part is your phone's network name. Click OK.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-obs-04-source-name.jpg\"},{\"@type\":\"HowToStep\",\"position\":4,\"name\":\"Place the picture\",\"text\":\"Right-click the source → Transform → Fit to screen. A portrait phone screen is narrow: place it on one side of your scene, or share in Landscape on Android. Scale it to its real size rather than stretching it, or it will look blurry. Leave the source in the scene: it stays the same NDI source whatever you share (Screen, Camera, Photos, PDF), and the picture comes back as soon as you start again.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-obs-05-layout.jpg\"},{\"@type\":\"HowToStep\",\"position\":5,\"name\":\"Check the connection and the sound\",\"text\":\"The app shows 1 in NDI receivers: OBS receives the picture. The sound comes with the NDI source: the sound of your apps (and your voice on iPhone if you turned the microphone on; the phone microphone with the Camera source). Check the source isn't muted in OBS's Audio Mixer. Photos and PDF send no sound.\",\"image\":\"https://docs.stream.studio/media/tutos/ss-07-receivers.jpg\"}]}"
---

This tutorial sends your phone's **screen** (or its camera, photos or a PDF) to **OBS Studio** as an NDI® source, over Wi-Fi, with no cable and no capture card.

:::note[Video tutorial]
The full video tutorial is coming soon.
<!-- YOUTUBE: youtube-ss-obs-en (embed here when published) -->
:::

## Before you start

- The phone and the computer are on the **same Wi-Fi network** (ideally 5 GHz), or the computer is wired to the same router. Not a guest network, not mobile data.
- iPhone and iPad: allow **Local network** when ScreenShare asks.

## 1. Install DistroAV and the NDI Runtime

OBS Studio doesn't receive NDI® on its own. Install, once:

- **OBS Studio 31.1.1 or later**.
- The free **DistroAV** plugin (formerly *obs-ndi*) and the **NDI Runtime 6** it needs. Follow the [DistroAV installation guide](https://github.com/DistroAV/DistroAV/wiki/1.-Installation):
  - **Windows**: run the installer from the [DistroAV releases](https://github.com/DistroAV/DistroAV/releases), or in a terminal: `winget install --exact --id DistroAV.DistroAV`. If the NDI Runtime is missing, get it from [ndi.link/NDIRedistV6](https://ndi.link/NDIRedistV6).
  - **Mac**: install the `.pkg` from the [DistroAV releases](https://github.com/DistroAV/DistroAV/releases) (or with Homebrew, see the guide) and the NDI Runtime from [ndi.link/NDIRedistV6Apple](https://ndi.link/NDIRedistV6Apple).
- **Restart OBS.** Under **Sources**, click **+**: the list now includes **NDI Source**.

<figure class="tuto-shot" id="media-obs-01-ndi-source-in-menu"><img src="/media/tutos/obs-01-ndi-source-in-menu.jpg" alt="OBS Studio: the + menu of the Sources dock lists NDI Source once DistroAV is installed." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>After installing DistroAV and restarting OBS, NDI Source appears in the + menu.</figcaption></figure>


## 2. Start sharing on the phone

- **iPhone and iPad** (**ScreenShare**): choose the **Screen** tile and tap **Start**. In the iOS sheet, choose **ScreenShare**, turn the **microphone** on if you want to send your voice, then tap **Start Broadcast**. For **Camera**, **Photos** or **PDF**, tap **Start Camera**, **Start Photos** or **Start PDF**.
- **Android** (**NDI ScreenShare**): choose **Screen** in the bottom bar, **Portrait** or **Landscape**, then tap **Start Streaming**. The first time, **Sound of your apps**: tap **Allow** (or **Continue without sound**), then accept Android's screen capture prompt.

<figure class="tuto-shot" id="media-ss-02-iphone-broadcast-sheet"><img src="/media/tutos/ss-02-iphone-broadcast-sheet.jpg" alt="iOS broadcast sheet: ScreenShare selected, microphone button and Start Broadcast." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>On iPhone and iPad, choose ScreenShare in the iOS sheet, then Start Broadcast.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-02-android-start"><img src="/media/tutos/ss-02-android-start.jpg" alt="NDI ScreenShare on Android: Screen source, Portrait or Landscape, Start Streaming." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>On Android, choose the orientation, then tap Start Streaming.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-03-android-sound"><img src="/media/tutos/ss-03-android-sound.jpg" alt="NDI ScreenShare on Android explains Sound of your apps before the screen capture prompt." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Tap Allow to send the sound of your apps, then accept Android&#x27;s screen capture prompt.</figcaption></figure>

Turn on **Do Not Disturb** first: notifications on the screen are sent too.

## 3. Add the NDI Source and pick the phone

In OBS, under **Sources**, click **+** → **NDI Source**, name it (for example « Phone screen ») and click **OK**. In **Source name**, pick:

- iPhone and iPad: « YOUR-DEVICE (Screenshare) »
- Android: « YOUR-DEVICE (Android Screen) »

The first part is your phone's network name. Click **OK**.

<figure class="tuto-loop" id="media-ss-obs-loop-select-source"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/ss-obs-loop-select-source.jpg" width="1280" height="720" aria-label="Animation: add an NDI Source in OBS and pick the phone&#x27;s Screenshare source; the phone screen appears." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/ss-obs-loop-select-source.webm" type="video/webm" /><source src="/media/tutos/ss-obs-loop-select-source.mp4" type="video/mp4" /></video><figcaption>Animation · add an NDI Source in OBS and pick the phone&#x27;s Screenshare source; the phone screen appears.</figcaption></figure>

<figure class="tuto-shot" id="media-ss-obs-04-source-name"><img src="/media/tutos/ss-obs-04-source-name.jpg" alt="OBS Studio NDI Source properties: the phone&#x27;s « (Screenshare) » source selected." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>iPhone/iPad: « DEVICE (Screenshare) ». Android: « DEVICE (Android Screen) ».</figcaption></figure>


## 4. Place the picture

Right-click the source → **Transform → Fit to screen**. A portrait phone screen is narrow: place it on one side of your scene, or share in **Landscape** on Android. Scale it to its real size rather than stretching it, or it will look blurry.

<figure class="tuto-shot" id="media-ss-obs-05-layout"><img src="/media/tutos/ss-obs-05-layout.jpg" alt="OBS Studio scene with the phone screen in portrait placed on the right side." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>A portrait phone screen is narrow: place it on one side, or share in Landscape on Android.</figcaption></figure>

Leave the source in the scene: it stays the **same NDI source** whatever you share (Screen, Camera, Photos, PDF), and the picture comes back as soon as you start again.

## 5. Check the connection and the sound

The app shows **1** in **NDI receivers**: OBS receives the picture.

<figure class="tuto-shot" id="media-ss-07-receivers"><img src="/media/tutos/ss-07-receivers.jpg" alt="ScreenShare while live: one NDI receiver connected." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>The app counts the NDI receivers: 1 means your software receives the picture.</figcaption></figure>

The sound comes with the NDI source: the sound of your apps (and your voice on iPhone if you turned the microphone on; the phone microphone with the Camera source). Check the source isn't muted in OBS's **Audio Mixer**. Photos and PDF send no sound.

## Recommended settings

| Where | Setting | Recommended |
|---|---|---|
| OBS → **Settings → Video** | **Base (Canvas) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Output (Scaled) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Common FPS Values** | Same as the phone: 30, or 25 under 50 Hz lighting |
| NDI Source → **Properties** | **Source name** | Your phone |
| NDI Source → **Properties** | **Bandwidth** | Keep the highest quality (default) |
| NDI Source → **Properties** | **Latency mode** | **Normal (safe)**; try a lower mode only if the picture stays smooth |

Photos and PDF are sent in 1080p: a 1920x1080 canvas shows them at full quality.

<figure class="tuto-shot" id="media-obs-08-video-settings"><img src="/media/tutos/obs-08-video-settings.jpg" alt="OBS Studio Settings, Video tab: canvas and output at 1920x1080, frame rate matching the phone." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Match OBS&#x27;s frame rate to the phone&#x27;s (30 fps, or 25 fps under 50 Hz lighting).</figcaption></figure>


## Delay and smoothness

- Use **5 GHz** Wi-Fi close to the router, and wire the computer: only the phone then uses Wi-Fi.
- Avoid heavy traffic on the same Wi-Fi (downloads, backups, video calls).
- Keep the phone plugged in and cool.
- Photos and PDF need far less bandwidth than the screen or the camera.
- Android on a weak network: the [Web Viewer](/en/ndi-screenshare/web-viewer/) in an OBS Browser source is lighter than NDI.

## Troubleshooting

**The source isn't in the Source name list**

1. Sharing is started (the app shows **LIVE** on iPhone/iPad, the stream timer on Android).
2. iPhone and iPad: **Settings → Privacy & Security → Local Network** → turn on **ScreenShare**.
3. Same Wi-Fi, same subnet, no guest network or **client isolation**, no VPN.
4. Firewall:
   - **Windows**: when Windows asks, allow OBS (or vMix) on **private networks**, and set your Wi-Fi or Ethernet connection as **Private**, not Public. Antivirus firewalls can also block NDI.
   - **Mac**: **System Settings → Network → Firewall**: allow incoming connections for OBS. **System Settings → Privacy & Security → Local Network**: allow OBS.
5. DistroAV **and** the NDI Runtime are installed (otherwise there's no **NDI Source** in OBS).
6. Discovery blocked (**mDNS**/multicast): allow multicast or mDNS in the router, or add the phone's IP address in **NDI Access Manager → Remote Sources** (free [NDI Tools](https://ndi.video/tools/)), then restart OBS. Android quick test: open the Web Viewer link on the computer; if it plays, the network is fine.

**Black picture**: apps that protect their videos send black (copy protection). On iPhone, check that **ScreenShare** was selected in the iOS sheet.

**No sound**: on iPhone, turn the microphone on in the iOS sheet for your voice; on Android, allow the microphone for NDI ScreenShare (**Settings → Apps → NDI ScreenShare → Permissions**) and restart streaming; in OBS, unmute the source.

Full list: [Troubleshooting](/en/ndi-screenshare/troubleshooting/).

---

NDI® is a registered trademark of Vizrt NDI AB.
