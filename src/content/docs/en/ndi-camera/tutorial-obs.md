---
title: "Tutorial: NDI Camera in OBS Studio with NDI®"
description: "Step by step: install DistroAV, start the live on your iPhone or Android phone, add the NDI Source in OBS, then tune sound, delay and quality."
sidebar:
  label: "Tutorial: OBS + NDI"
head:
  - tag: script
    attrs:
      type: application/ld+json
    content: "{\"@context\":\"https://schema.org\",\"@type\":\"HowTo\",\"name\":\"Tutorial: NDI Camera in OBS Studio with NDI®\",\"description\":\"Step by step: install DistroAV, start the live on your iPhone or Android phone, add the NDI Source in OBS, then tune sound, delay and quality.\",\"inLanguage\":\"en\",\"totalTime\":\"PT10M\",\"tool\":[{\"@type\":\"HowToTool\",\"name\":\"OBS Studio\"},{\"@type\":\"HowToTool\",\"name\":\"DistroAV\"},{\"@type\":\"HowToTool\",\"name\":\"NDI Runtime\"},{\"@type\":\"HowToTool\",\"name\":\"Stream Studio NDI Camera\"}],\"step\":[{\"@type\":\"HowToStep\",\"position\":1,\"name\":\"Install DistroAV and the NDI Runtime\",\"text\":\"OBS Studio doesn't receive NDI® on its own. Install, once: - OBS Studio 31.1.1 or later. - The free DistroAV plugin (formerly *obs-ndi*) and the NDI Runtime 6 it needs. Follow the DistroAV installation guide: - Windows: run the installer from the DistroAV releases, or in a terminal: winget install --exact --id DistroAV.DistroAV. If the NDI Runtime is missing, get it from ndi.link/NDIRedistV6. - Mac: install the .pkg from the DistroAV releases (or with Homebrew, see the guide) and the NDI Runtime from ndi.link/NDIRedistV6Apple. - Restart OBS. Under Sources, click +: the list now includes NDI So\",\"image\":\"https://docs.stream.studio/media/tutos/obs-01-ndi-source-in-menu.jpg\"},{\"@type\":\"HowToStep\",\"position\":2,\"name\":\"Name the phone and choose the quality\",\"text\":\"Open Stream Studio NDI Camera. - Name: on iPhone, General settings → Device Name; on Android, Settings → Device name. This is the name OBS will show. Give each phone its own name, for example « iPhone – Cam 1 ». - Resolution: 720p · recommended to start. Choose 1080p on fast 5 GHz Wi-Fi, 4K with a USB-C Ethernet adapter. - Frame rate (Video → Frame rate): 25 or 50 fps under 50 Hz lighting (Europe…), 30 or 60 fps under 60 Hz lighting (North America…). This avoids flicker. On iPhone, allow Local network when the app asks: without it, the computer can't see the iPhone.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-02-settings-iphone.jpg\"},{\"@type\":\"HowToStep\",\"position\":3,\"name\":\"Start the live\",\"text\":\"Tap Live (iPhone) or Start live (Android). The badge shows LIVE and your camera name. Your computer can only see the phone while it is live.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-03-live-iphone.jpg\"},{\"@type\":\"HowToStep\",\"position\":4,\"name\":\"Add an NDI Source in OBS\",\"text\":\"In OBS, under Sources, click + and choose NDI Source. Keep Create new, type a name (for example « iPhone – Cam 1 ») and click OK.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-04-create-source.jpg\"},{\"@type\":\"HowToStep\",\"position\":5,\"name\":\"Select your phone in Source name\",\"text\":\"The properties window opens. Open the Source name list and pick your phone. NDI lists sources as « NETWORK-NAME (camera name) », for example « IPHONE (iPhone – Cam 1) »: look for your camera name in brackets. The picture appears in the preview. Click OK. The phone isn't in the list? See Troubleshooting below.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-05-source-name.jpg\"},{\"@type\":\"HowToStep\",\"position\":6,\"name\":\"Fit the picture and check the connection\",\"text\":\"Right-click the source → Transform → Fit to screen (Ctrl+F on Windows, Cmd+F on Mac). On the phone, the badge now shows 1 connected. Leave the source in your scene: OBS shows nothing while the phone isn't live, and the picture comes back by itself when you start the live again.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-06-in-scene.jpg\"},{\"@type\":\"HowToStep\",\"position\":7,\"name\":\"Sound\",\"text\":\"With NDI, the phone's sound comes with the picture: it appears in OBS's Audio Mixer under the source name. Choose the microphone in the app's Audio panel (built-in mic, wired mic, AirPods…). The microphone button must not be red (muted). Sound ahead of or behind the picture? In the Audio Mixer, open the source's menu → Advanced Audio Properties and adjust Sync Offset.\",\"image\":\"https://docs.stream.studio/media/tutos/nc-obs-07-audio-mixer.jpg\"}]}"
---

This tutorial connects **Stream Studio NDI Camera** (iPhone or Android) to **OBS Studio** over NDI®: the lowest delay and the tally light. It takes about 10 minutes the first time, then a few seconds. No NDI? The [Browser source](/en/ndi-camera/obs/) works with nothing to install.

:::note[Video tutorial]
The full video tutorial is coming soon.
<!-- YOUTUBE: youtube-nc-obs-en (embed here when published) -->
:::

## Before you start

- The phone and the computer are on the **same network**: same Wi-Fi, ideally **5 GHz** (or Wi-Fi 6), or the computer wired to the same router. Not a guest network, not mobile data.
- NDI® is heavy: about **45 Mbit/s in 720p**, **100 Mbit/s in 1080p** and **400 Mbit/s in 4K**, per receiver. Start in **720p**.

## 1. Install DistroAV and the NDI Runtime

OBS Studio doesn't receive NDI® on its own. Install, once:

- **OBS Studio 31.1.1 or later**.
- The free **DistroAV** plugin (formerly *obs-ndi*) and the **NDI Runtime 6** it needs. Follow the [DistroAV installation guide](https://github.com/DistroAV/DistroAV/wiki/1.-Installation):
  - **Windows**: run the installer from the [DistroAV releases](https://github.com/DistroAV/DistroAV/releases), or in a terminal: `winget install --exact --id DistroAV.DistroAV`. If the NDI Runtime is missing, get it from [ndi.link/NDIRedistV6](https://ndi.link/NDIRedistV6).
  - **Mac**: install the `.pkg` from the [DistroAV releases](https://github.com/DistroAV/DistroAV/releases) (or with Homebrew, see the guide) and the NDI Runtime from [ndi.link/NDIRedistV6Apple](https://ndi.link/NDIRedistV6Apple).
- **Restart OBS.** Under **Sources**, click **+**: the list now includes **NDI Source**.

<figure class="tuto-shot" id="media-obs-01-ndi-source-in-menu"><img src="/media/tutos/obs-01-ndi-source-in-menu.jpg" alt="OBS Studio: the + menu of the Sources dock lists NDI Source once DistroAV is installed." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>After installing DistroAV and restarting OBS, NDI Source appears in the + menu.</figcaption></figure>


## 2. Name the phone and choose the quality

Open **Stream Studio NDI Camera**.

- **Name**: on iPhone, **General settings → Device Name**; on Android, **Settings → Device name**. This is the name OBS will show. Give each phone its own name, for example « iPhone – Cam 1 ».
- **Resolution**: **720p · recommended** to start. Choose **1080p** on fast 5 GHz Wi-Fi, **4K** with a USB-C Ethernet adapter.
- **Frame rate** (**Video → Frame rate**): **25 or 50 fps** under 50 Hz lighting (Europe…), **30 or 60 fps** under 60 Hz lighting (North America…). This avoids flicker.

On iPhone, allow **Local network** when the app asks: without it, the computer can't see the iPhone.

<figure class="tuto-shot" id="media-nc-02-settings-iphone"><img src="/media/tutos/nc-02-settings-iphone.jpg" alt="NDI Camera on iPhone, General settings: Device Name, Resolution 720p and Frame rate." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Give the phone a clear name: it is the name you will pick in your software.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-02-settings-android"><img src="/media/tutos/nc-02-settings-android.jpg" alt="NDI Camera on Android, Settings: Device name, Resolution 720p and Frame rate." width="740" height="1600" loading="lazy" decoding="async" style="max-width:360px;width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>On Android, the same settings are in the Settings panel.</figcaption></figure>


## 3. Start the live

Tap **Live** (iPhone) or **Start live** (Android). The badge shows **LIVE** and your camera name. Your computer can only see the phone **while it is live**.

<figure class="tuto-shot" id="media-nc-03-live-iphone"><img src="/media/tutos/nc-03-live-iphone.jpg" alt="NDI Camera on iPhone during the live: the LIVE badge shows the camera name." width="1600" height="740" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Tap Live: your computer can only see the phone while it is live.</figcaption></figure>


## 4. Add an NDI Source in OBS

In OBS, under **Sources**, click **+** and choose **NDI Source**. Keep **Create new**, type a name (for example « iPhone – Cam 1 ») and click **OK**.

<figure class="tuto-shot" id="media-nc-obs-04-create-source"><img src="/media/tutos/nc-obs-04-create-source.jpg" alt="OBS Studio: naming the new NDI Source before clicking OK." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Name the source after the camera, for example « iPhone – Cam 1 ».</figcaption></figure>


## 5. Select your phone in Source name

The properties window opens. Open the **Source name** list and pick your phone. NDI lists sources as « NETWORK-NAME (camera name) », for example « IPHONE (iPhone – Cam 1) »: look for your camera name in brackets. The picture appears in the preview. Click **OK**.

<figure class="tuto-loop" id="media-nc-obs-loop-select-source"><video autoplay muted loop playsinline preload="metadata" poster="/media/tutos/nc-obs-loop-select-source.jpg" width="1280" height="720" aria-label="Animation: in the NDI Source properties, open Source name, pick the phone, the picture appears, click OK." style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)"><source src="/media/tutos/nc-obs-loop-select-source.webm" type="video/webm" /><source src="/media/tutos/nc-obs-loop-select-source.mp4" type="video/mp4" /></video><figcaption>Animation · in the NDI Source properties, open Source name, pick the phone, the picture appears, click OK.</figcaption></figure>

<figure class="tuto-shot" id="media-nc-obs-05-source-name"><img src="/media/tutos/nc-obs-05-source-name.jpg" alt="OBS Studio NDI Source properties: the phone selected in the Source name list." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>The list shows « NETWORK-NAME (camera name) »: pick the one with your camera name.</figcaption></figure>

The phone isn't in the list? See [Troubleshooting](#troubleshooting) below.

## 6. Fit the picture and check the connection

Right-click the source → **Transform → Fit to screen** (Ctrl+F on Windows, Cmd+F on Mac). On the phone, the badge now shows **1 connected**.

<figure class="tuto-shot" id="media-nc-obs-06-in-scene"><img src="/media/tutos/nc-obs-06-in-scene.jpg" alt="OBS Studio showing the iPhone camera full frame in the scene." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Right-click the source → Transform → Fit to screen. On the phone, the badge shows « 1 connected ».</figcaption></figure>

Leave the source in your scene: OBS shows nothing while the phone isn't live, and the picture comes back by itself when you start the live again.

## 7. Sound

With NDI, the phone's sound comes **with the picture**: it appears in OBS's **Audio Mixer** under the source name. Choose the microphone in the app's **Audio** panel (built-in mic, wired mic, AirPods…). The microphone button must not be red (muted).

<figure class="tuto-shot" id="media-nc-obs-07-audio-mixer"><img src="/media/tutos/nc-obs-07-audio-mixer.jpg" alt="OBS Studio Audio Mixer: the iPhone&#x27;s sound arrives with the NDI Source." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>The sound comes with the NDI Source. Adjust Sync Offset in Advanced Audio Properties if needed.</figcaption></figure>

Sound ahead of or behind the picture? In the Audio Mixer, open the source's menu → **Advanced Audio Properties** and adjust **Sync Offset**.

## Recommended settings

| Where | Setting | Recommended |
|---|---|---|
| OBS → **Settings → Video** | **Base (Canvas) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Output (Scaled) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Common FPS Values** | Same as the phone: 30, or 25 under 50 Hz lighting |
| NDI Source → **Properties** | **Source name** | Your phone |
| NDI Source → **Properties** | **Bandwidth** | Keep the highest quality (default) |
| NDI Source → **Properties** | **Latency mode** | **Normal (safe)**; try a lower mode only if the picture stays smooth |

<figure class="tuto-shot" id="media-obs-08-video-settings"><img src="/media/tutos/obs-08-video-settings.jpg" alt="OBS Studio Settings, Video tab: canvas and output at 1920x1080, frame rate matching the phone." width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" /><figcaption>Match OBS&#x27;s frame rate to the phone&#x27;s (30 fps, or 25 fps under 50 Hz lighting).</figcaption></figure>


## Delay and smoothness

- NDI gives the **lowest delay** of the app's three outputs, provided the network keeps up.
- Watch the app's **network pill**: green = OK, orange = limited, red = saturated. When it's red, tap the **Switch to 720p** banner.
- Stabilization adds a little delay: turn it off for the shortest delay.
- Several receivers (OBS on two computers…) each get their own NDI copy: the bandwidth adds up.

## Troubleshooting

**The phone isn't in the Source name list**

1. Is the live on? The phone only exists on the network during the live.
2. iPhone: **Settings → Privacy & Security → Local Network** → turn on NDI Camera.
3. Same network and same subnet? Guest, hotel, office or school Wi-Fi often use **client isolation** (AP isolation): devices can't see each other. Use your own router or the phone's hotspot.
4. Firewall:
   - **Windows**: when Windows asks, allow OBS (or vMix) on **private networks**, and set your Wi-Fi or Ethernet connection as **Private**, not Public. Antivirus firewalls can also block NDI.
   - **Mac**: **System Settings → Network → Firewall**: allow incoming connections for OBS. **System Settings → Privacy & Security → Local Network**: allow OBS.
5. VPN: turn it off on the computer and on the phone.
6. **Quick test**: open `http://PHONE-IP:8080` in a browser on the computer (the link is in **Browser pages** in the app's settings). If the page loads, the network is fine: NDI discovery (**mDNS**) is blocked, or DistroAV/the NDI Runtime is missing. Allow multicast/mDNS in the router, or add the phone's IP address in **NDI Access Manager → Remote Sources** (free [NDI Tools](https://ndi.video/tools/)), then restart OBS.
7. Still nothing: restart the app and OBS. More in the [DistroAV troubleshooting guide](https://github.com/DistroAV/DistroAV/wiki/2.-Troubleshooting).

**The picture stutters or freezes**

- Lower the resolution to **720p**, move closer to the router, use **5 GHz** Wi-Fi, wire the computer, or use a **USB-C Ethernet adapter** on the phone.
- Match the frame rates (phone and OBS: both 30 or both 25).
- A hot phone slows down: plug it in, remove the case.

**No sound**

- The microphone button in the app isn't red; the app has microphone access.
- The source isn't muted in OBS's **Audio Mixer**.
- AirPods are connected to the phone, not to the computer.

Full list: [Troubleshooting](/en/ndi-camera/troubleshooting/).

---

NDI® is a registered trademark of Vizrt NDI AB.
