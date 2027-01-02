---
title: vMix and Wirecast
description: Add your phone as an NDI® input in vMix or Wirecast. Nothing to install on the computer.
---

vMix and Wirecast receive NDI® out of the box: there is **nothing to install** on the computer. Your phone appears as an NDI source on the network.

:::tip[Step-by-step tutorial]
Screenshots, animations and troubleshooting: [Tutorial: share your phone screen in vMix](/en/ndi-screenshare/tutorial-vmix/).
:::

## Before you start

- The phone and the computer are on the **same network** (same Wi-Fi; the computer can be wired to the same router).
- Sharing is started in the app:
  - **iPhone and iPad**: **Start**, then **Start Broadcast** in the iOS sheet (Screen), or **Start Camera**, **Start Photos**, **Start PDF**.
  - **Android**: **Start Streaming**.

## vMix

1. Click **Add Input** (bottom left), then choose **NDI** (in the list, or in the **NDI / Desktop Capture** tab depending on your version).
2. Select your phone:
   - iPhone and iPad: « YOUR-DEVICE (Screenshare) »
   - Android: « YOUR-DEVICE (Android Screen) »
3. Click **OK**. The input appears with the picture and the sound.

## Wirecast

1. Click **+** on a layer to add a shot, then choose the **NDI** source type.
2. Select your phone in the list of NDI sources on the network (same names as above).
3. The shot shows the picture of your phone.

## Other NDI apps

Any app that receives NDI works the same way: for example **NDI Studio Monitor** (free, in NDI Tools) to check the picture on the computer, or **TriCaster**. Look for the same source name.

:::tip[One source for everything]
The NDI source stays the same whatever you share: switch from **Screen** to **PDF** or **Camera** in the app, and vMix or Wirecast keep the same input.
:::

## Tips

- Use 5 GHz Wi-Fi, or a wired network on the computer, for a smoother picture.
- Turn on **Do Not Disturb** on the phone so notifications stay out of your stream.
- No NDI source in the list? See [Troubleshooting](/en/ndi-screenshare/troubleshooting/).
- Android without NDI: vMix can show a web page as an input (**Web Browser**). Use the [Web Viewer](/en/ndi-screenshare/web-viewer/) link.
