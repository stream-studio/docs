---
title: NDI ScreenShare
description: Send your phone's screen, camera, photos or a PDF to OBS, vMix or Wirecast as an NDI® source over Wi-Fi. No cables, no capture card.
sidebar:
  label: Overview
---

**NDI ScreenShare** (called **ScreenShare** on iPhone and iPad) turns your phone into an NDI® source on your local network. Your computer receives the picture over Wi-Fi, with no cable and no capture card, in OBS Studio, vMix, Wirecast or any app that receives NDI.

## Four sources, one app

Pick what to send. Your production software always sees the **same NDI source**, whatever you share.

| Source | What it sends | Sound |
|---|---|---|
| **Screen** | Everything on your screen: apps, games, presentations | Sound of your apps (and your voice on iPhone if you turn the microphone on) |
| **Camera** | Front or back camera, live, in 1080p | Phone microphone (optional) |
| **Photos** | A slideshow of photos from your library, in 1080p | None |
| **PDF** | Your slides, page by page, in 1080p | None |

Details for each source: [The four sources](/en/ndi-screenshare/sources/).

## iPhone/iPad or Android: what's different

| | iPhone and iPad | Android |
|---|---|---|
| **App name** | ScreenShare | NDI ScreenShare |
| **NDI source name** | « YOUR-DEVICE (Screenshare) » | « YOUR-DEVICE (Android Screen) » |
| **Start screen sharing** | Through the iOS **Start Broadcast** sheet | **Start Streaming** button, then Android's screen capture prompt |
| **Screen sharing in the background** | Yes, you can leave the app | Yes, a notification shows that you're live |
| **Camera, Photos, PDF** | Keep the app open | Keep streaming in the background |
| **Web Viewer (browser link)** | No | Yes, see [Web Viewer](/en/ndi-screenshare/web-viewer/) |

The first part of the NDI source name is your device's network name, so it differs from one phone to another. The part in brackets is always the same.

## What you need

- A phone or tablet with the app installed: iPhone or iPad with iOS 17.5 or later, or Android 12 or later.
- A computer on the **same network** as the phone (same Wi-Fi, ideally 5 GHz; the computer can also be wired to the same router).
- NDI on the computer:
  - **OBS Studio**: the free **DistroAV** plugin and the **NDI Runtime**. See [OBS Studio](/en/ndi-screenshare/obs/).
  - **vMix** and **Wirecast**: nothing to install, they receive NDI out of the box. See [vMix and Wirecast](/en/ndi-screenshare/vmix-wirecast/).
- When the app asks, allow **Local network** (iPhone/iPad). Without it, your computer cannot find the phone.

## Quick start

### On iPhone and iPad

1. Open **ScreenShare**. The first time, the introduction asks for **Local network** access: tap **Allow local network**.
2. Connect the iPhone and the computer to the same Wi-Fi network.
3. Choose the **Screen** tile and tap **Start**. The iOS broadcast sheet opens: choose **ScreenShare**, turn the microphone on if you want to send your voice, then tap **Start Broadcast**.
4. On the computer, add an NDI source and pick « YOUR-DEVICE (Screenshare) ». In OBS: **Sources → + → NDI™ Source**. See [OBS Studio](/en/ndi-screenshare/obs/).
5. The app shows **LIVE** and the number of **NDI receivers**. You're live!

To stop, tap **Stop** in the app, or the red recording indicator at the top of the screen.

### On Android

1. Open **NDI ScreenShare** and choose **Screen** in the bottom bar.
2. Connect the phone and the computer to the same Wi-Fi network.
3. Choose **Portrait** or **Landscape**, then tap **Start Streaming**.
4. The first time, the app explains **Sound of your apps**: tap **Allow** to send the sound of your apps, or **Continue without sound**. Then accept Android's screen capture prompt.
5. On the computer, add an NDI source and pick « YOUR-DEVICE (Android Screen) ». No NDI in your software? Use the [Web Viewer](/en/ndi-screenshare/web-viewer/) link instead.
6. The app shows the number of **NDI receivers** and **Web viewers**. A notification stays visible while you're live, with a **Stop** button.

:::tip[Turn on Do Not Disturb]
When you share your screen, notifications that pop up are sent too. Turn on **Do Not Disturb** before going live.
:::

:::note[Free version]
The app is free and every source works. The free version adds a watermark to the picture; [ScreenShare Pro](/en/ndi-screenshare/pro/) removes it.
:::

## Next steps

- [OBS Studio](/en/ndi-screenshare/obs/): install DistroAV and add the NDI source.
- [vMix and Wirecast](/en/ndi-screenshare/vmix-wirecast/): add an NDI input.
- [Web Viewer](/en/ndi-screenshare/web-viewer/) (Android): watch in any browser, or in OBS without NDI.
- [Troubleshooting](/en/ndi-screenshare/troubleshooting/): source not visible, lag, no sound, watermark.

---

NDI® is a registered trademark of Vizrt NDI AB.
