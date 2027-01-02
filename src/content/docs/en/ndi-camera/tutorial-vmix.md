---
title: "Tutorial: NDI Camera in vMix"
description: "Step by step: add your iPhone or Android phone as an NDI® input in vMix, use the tally light, and fix a missing source or a stuttering picture."
sidebar:
  label: "Tutorial: vMix + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tutorial: NDI Camera in vMix\",\"description\":\"Step by step: add your iPhone or Android phone as an NDI® input in vMix, use the tally light, and fix a missing source or a stuttering picture.\",\"inLanguage\":\"en\",\"totalTime\":\"PT5M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"vMix\"},{\"@type\":\"HowToTool\",\"name\":\"Stream Studio NDI Camera\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Name the phone and choose the quality\",\"text\":\"Open Stream Studio NDI Camera. Set the Device Name (iPhone: General settings; Android: Settings → Device name), for example « Cam 1 – Host »: it's the name vMix shows. Start in 720p · recommended, with 25 fps (50 Hz countries) or 30 fps (60 Hz countries), like your vMix project.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-02-settings-iphone.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Start the live\",\"text\":\"Tap Live (iPhone) or Start live (Android). The badge shows LIVE and your camera name.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-03-live-iphone.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"Add the NDI input in vMix\",\"text\":\"1. Click Add Input at the bottom left. 2. Open the NDI / Desktop Capture tab. NDI sources on the network appear automatically with a thumbnail, grouped by device name. 3. Select your phone, for example « IPHONE (Cam 1 – Host) », and click OK. The input appears with the picture and the sound. To change the source of an input later, right-click it. Reference: vMix NDI help.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-vmix-04-add-input.jpg\"},{\"@type\":\"HowToStep\",\"position\":4,\"name\":\"Use the tally light\",\"text\":\"vMix tells the phone when it's on air: - input in Preview → green border on the phone; - input on Program → red border and On air in the badge. The person on camera knows when they're live, handy in multi-camera.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-vmix-06-tally-program.jpg\"},{\"@type\":\"HowToStep\",\"position\":5,\"name\":\"Sound and input settings\",\"text\":\"- The NDI input carries the phone's sound: check that the input's audio is on in the vMix audio mixer. Choose the microphone in the app's Audio panel. If the level is too hot, vMix's input Audio Settings offer a -20dB Pad. - vMix's NDI input has Low Bandwidth Mode (lighter, lower quality) and Increase Buffer Size (smoother on unstable Wi-Fi, about 5 frames more delay). Leave both off unless you need them.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-vmix-07-input-settings.jpg\"}]}"
---

vMix receives NDI® out of the box: there is **nothing to install** on the computer. This tutorial adds **Stream Studio NDI Camera** (iPhone or Android) as a vMix input, with the tally light on the phone.

:::note[Video tutorial]
The full video tutorial is coming soon.
<!-- YOUTUBE: youtube-nc-vmix-en (embed here when published) -->
:::

## Before you start

- The phone and the computer are on the **same network**: same Wi-Fi, ideally **5 GHz** (or Wi-Fi 6), or the computer wired to the same router. Not a guest network, not mobile data.
- NDI® is heavy: about **45 Mbit/s in 720p**, **100 Mbit/s in 1080p** and **400 Mbit/s in 4K**, per receiver. Start in **720p**.
- vMix runs on **Windows**. When Windows asks, allow vMix on **private networks**.

## 1. Name the phone and choose the quality

Open **Stream Studio NDI Camera**. Set the **Device Name** (iPhone: **General settings**; Android: **Settings → Device name**), for example « Cam 1 – Host »: it's the name vMix shows. Start in **720p · recommended**, with **25 fps** (50 Hz countries) or **30 fps** (60 Hz countries), like your vMix project.

<figure class="tuto-shot" id="media-nc-02-settings-iphone"><img src="/media/tutos/nc-02-settings-iphone.jpg" alt="NDI Camera on iPhone, General settings: Device Name, Resolution 720p and Frame rate." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Give the phone a clear name: it is the name you will pick in your software.</figcaption></figure>


## 2. Start the live

Tap **Live** (iPhone) or **Start live** (Android). The badge shows **LIVE** and your camera name.

<figure class="tuto-shot" id="media-nc-03-live-iphone"><img src="/media/tutos/nc-03-live-iphone.jpg" alt="NDI Camera on iPhone during the live: the LIVE badge shows the camera name." width="1600" height="740" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Tap Live: your computer can only see the phone while it is live.</figcaption></figure>


## 3. Add the NDI input in vMix

1. Click **Add Input** at the bottom left.
2. Open the **NDI / Desktop Capture** tab. NDI sources on the network appear automatically with a thumbnail, grouped by device name.
3. Select your phone, for example « IPHONE (Cam 1 – Host) », and click **OK**. The input appears with the picture and the sound.

<figure class="tuto-shot" id="media-nc-vmix-04-add-input"><img src="/media/tutos/nc-vmix-04-add-input.jpg" alt="vMix main window: the Add Input button at the bottom left." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Click Add Input at the bottom left.</figcaption></figure>

<figure class="tuto-loop" id="media-nc-vmix-loop-add-input"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/nc-vmix-loop-add-input.jpg" width="1280" height="720" aria-label="Animation: Add Input, NDI / Desktop Capture tab, pick the phone, OK, the input appears." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/nc-vmix-loop-add-input.webm" type="video/webm" /><source src="/media/tutos/nc-vmix-loop-add-input.mp4" type="video/mp4" /></video><figcaption>Animation · Add Input, NDI / Desktop Capture tab, pick the phone, OK, the input appears.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-vmix-05-ndi-tab"><img src="/media/tutos/nc-vmix-05-ndi-tab.jpg" alt="vMix Input Select window, NDI / Desktop Capture tab, with the phone selected." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>NDI sources are listed automatically with a thumbnail, grouped by device name.</figcaption></figure>

To change the source of an input later, right-click it. Reference: [vMix NDI help](https://www.vmix.com/help28/NDINetworkDeviceInterface.html).

## 4. Use the tally light

vMix tells the phone when it's on air:

- input in **Preview** → **green border** on the phone;
- input on **Program** → **red border** and **On air** in the badge.

The person on camera knows when they're live, handy in [multi-camera](/en/ndi-camera/multicam/).

<figure class="tuto-shot" id="media-nc-vmix-06-tally-program"><img src="/media/tutos/nc-vmix-06-tally-program.jpg" alt="vMix: the phone input is on Program (red)." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Put the input in Preview (green) or Program (red): the phone shows the same color.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-06-tally-iphone"><img src="/media/tutos/nc-06-tally-iphone.jpg" alt="NDI Camera on iPhone with the red tally border and On air in the badge." width="1600" height="740" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Red border: you are on air. Green border: you are in preview.</figcaption></figure>


## 5. Sound and input settings

- The NDI input carries the phone's sound: check that the input's audio is on in the vMix audio mixer. Choose the microphone in the app's **Audio** panel. If the level is too hot, vMix's input **Audio Settings** offer a **-20dB Pad**.
- vMix's NDI input has **Low Bandwidth Mode** (lighter, lower quality) and **Increase Buffer Size** (smoother on unstable Wi-Fi, about 5 frames more delay). Leave both off unless you need them.

<figure class="tuto-shot" id="media-nc-vmix-07-input-settings"><img src="/media/tutos/nc-vmix-07-input-settings.jpg" alt="vMix NDI input settings: Low Bandwidth Mode and Increase Buffer Size." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Leave both off by default. On unstable Wi-Fi, Increase Buffer Size adds about 5 frames of delay but smooths the picture.</figcaption></figure>


## Recommended settings

| Where | Setting | Recommended |
|---|---|---|
| App | **Resolution** | **720p · recommended**; 1080p on fast 5 GHz Wi-Fi or cable |
| App | **Frame rate** | Same as the vMix project (25 or 30, 50 or 60) |
| App | **Device Name** | One clear name per phone |
| vMix NDI input | **Low Bandwidth Mode** | Off (on only for a preview or a weak network) |
| vMix NDI input | **Increase Buffer Size** | Off; on if the Wi-Fi is unstable |

## Delay and smoothness

- NDI is the lowest-delay output of the app. **Increase Buffer Size** trades about 5 frames of delay for smoothness.
- The app's network pill turns orange or red when the network can't keep up: switch to 720p or use a cable.
- Each NDI receiver (vMix plus a monitor, for example) gets its own copy: the bandwidth adds up.

## Troubleshooting

**The phone isn't in the NDI / Desktop Capture list**

1. The live is on (**LIVE** badge).
2. iPhone: **Local Network** allowed for NDI Camera in iOS **Settings → Privacy & Security**.
3. Same network, no guest Wi-Fi or client isolation, no VPN.
4. Windows firewall: vMix allowed on **private networks**, and the network set as **Private**. Antivirus firewalls can block NDI too.
5. Quick test: open `http://PHONE-IP:8080` in a browser on the PC. If it loads, NDI discovery (mDNS) is blocked: allow multicast in the router, or add the phone's IP in **NDI Access Manager → Remote Sources** (free [NDI Tools](https://ndi.video/tools/)), then restart vMix.
6. No NDI at all? vMix can show the phone through a **Web Browser** input with `http://PHONE-IP:8080` (no tally, much less bandwidth).

**The picture stutters**: switch to 720p, use 5 GHz Wi-Fi or a cable, try **Increase Buffer Size**, match the frame rate to the project.

**No sound**: the input's audio is on in vMix, the app's microphone isn't muted.

Full list: [Troubleshooting](/en/ndi-camera/troubleshooting/).

---

NDI® is a registered trademark of Vizrt NDI AB.
