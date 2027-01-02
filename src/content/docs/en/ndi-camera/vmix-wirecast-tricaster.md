---
title: vMix, Wirecast, TriCaster
description: Add your iPhone as an NDI® input in vMix, Wirecast or TriCaster.
---

vMix, Wirecast and TriCaster support NDI® out of the box: there is **nothing to install**. Your iPhone appears as an NDI source on the network.

:::tip[Step-by-step tutorial]
Screenshots, animations and troubleshooting for vMix: [Tutorial: NDI Camera in vMix](/en/ndi-camera/tutorial-vmix/).
:::

## Before you start

- The iPhone and the computer are on the **same network**. NDI needs a fast connection: 5 GHz Wi-Fi or a USB-C Ethernet adapter. See [Network](/en/ndi-camera/network/).
- Stream Studio NDI Camera is open on the iPhone.

## Steps

1. On the iPhone, tap **Live**. The badge shows **LIVE** and your camera name, for example « Stream Studio Cam A1B ».
2. In your software, add an NDI input:
   - **vMix**: **Add Input → NDI**, then select « Stream Studio Cam A1B ».
   - **Wirecast**: add a new shot and choose your iPhone from the NDI sources.
   - **TriCaster**: in an input's configuration, choose your iPhone from the NDI sources on the network.
3. The image appears. On the iPhone, the badge shows **1 connected**.

:::note[Screenshot]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
Screenshot coming soon.
:::

## Tally light

When your software sends tally information, the iPhone shows it:

- **Red border** and **On air** in the badge: your camera is live on the program output.
- **Green border**: your camera is in preview, ready to go.

This helps the person on camera know when they're on air. See [Multi-camera](/en/ndi-camera/multicam/).

## Tips

- Rename the camera in **General settings → Device Name** (for example "Cam 1 – Host"). The new name is what your software shows.
- If the image freezes or stutters, lower the resolution to **720p** or use a cable. The app shows a red **Network saturated** banner when the network can't keep up.
- The image follows the iPhone's orientation when you start the live. To always send landscape, set **General settings → Orientation → Always landscape**.

:::tip[No NDI? Use the browser link]
vMix can also show a web page as an input (**Web Browser**). Use the link `http://IP:8080` from the app, just like the [OBS Browser source](/en/ndi-camera/obs/). You lose the tally light but need much less bandwidth.
:::

If your iPhone doesn't show up in the list, see [Camera not found](/en/ndi-camera/troubleshooting/#camera-not-found-in-obs-vmix-or-zoom).
