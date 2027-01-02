---
title: OBS Studio
description: Add your phone's screen, camera, photos or PDF to OBS Studio as an NDI® source with the free DistroAV plugin, or with the Web Viewer on Android.
---

OBS Studio doesn't receive NDI® on its own: it needs the free **DistroAV** plugin (formerly *obs-ndi*) and the **NDI Runtime**. You install them once, then your phone appears in OBS like any other source.

```text
Phone (ScreenShare)  ──Wi-Fi──▶  Router  ──Wi-Fi or cable──▶  Computer (OBS + DistroAV)
```

On Android, you can also skip NDI and use the [Web Viewer](/en/ndi-screenshare/web-viewer/) link in a Browser source (see below).

:::tip[Step-by-step tutorial]
Screenshots, animations and troubleshooting: [Tutorial: share your phone screen in OBS Studio](/en/ndi-screenshare/tutorial-obs/).
:::

## 1. Install DistroAV and the NDI Runtime

1. Follow the [DistroAV installation guide](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) for your system (Windows, macOS or Linux). It installs the plugin and tells you how to get the **NDI Runtime**.
2. Restart OBS.
3. Check: when you click **+** under **Sources**, the list now includes **NDI™ Source**.

:::caution[Windows firewall]
The first time OBS receives NDI, Windows may ask whether to allow it on the network. Allow it on **private networks**, and make sure your Wi-Fi is set as a **Private** network, not Public.
:::

## 2. Start sharing on the phone

- **iPhone and iPad**: choose a source (for example **Screen**) and tap **Start**, then **Start Broadcast** in the iOS sheet. For Camera, Photos and PDF, tap **Start Camera**, **Start Photos** or **Start PDF**.
- **Android**: choose a source in the bottom bar and tap **Start Streaming**.

The phone and the computer must be on the **same Wi-Fi network**.

## 3. Add the NDI source in OBS

1. Under **Sources**, click **+** and choose **NDI™ Source**. Give it a name (for example "Phone") and click **OK**.
2. In **Source name**, select your phone:
   - iPhone and iPad: « YOUR-DEVICE (Screenshare) »
   - Android: « YOUR-DEVICE (Android Screen) »
3. Click **OK**. The picture appears, and the app shows **1** in **NDI receivers**.

The sound (sound of your apps, microphone) comes with the NDI source. Check that the source isn't muted in OBS's **Audio Mixer**.

:::tip[Add the source once]
Leave the NDI source in your scene. OBS shows nothing while the phone isn't sharing, and the picture comes back as soon as you start again, whatever the source (Screen, Camera, Photos or PDF).
:::

:::tip[Fit the picture]
Right-click the source, then **Transform → Fit to screen**. A phone screen shared in portrait is narrow: place it on one side of your scene, or share in **Landscape** on Android.
:::

## No NDI? The Web Viewer (Android)

On Android, the app also gives a private **Web Viewer** link, for example `http://192.168.1.42:8080/?k=…`. In OBS:

1. Under **Sources**, click **+** and choose **Browser**.
2. In **URL**, paste the full link copied from the app (with the end `?k=…`).
3. Set **Width** 1920 and **Height** 1080 (or 1080 × 1920 for a portrait stream).
4. Tick **Control audio via OBS** to get the sound in OBS.

See [Web Viewer](/en/ndi-screenshare/web-viewer/) for details. The Web Viewer doesn't exist on iPhone and iPad.

## The source doesn't appear in the list?

- Is sharing started on the phone?
- Same Wi-Fi network, without client isolation (guest networks)?
- Firewall: OBS allowed on private networks?
- On iPhone and iPad: is **Local Network** allowed for ScreenShare in iOS **Settings**?

Full checklist: [Troubleshooting](/en/ndi-screenshare/troubleshooting/).
