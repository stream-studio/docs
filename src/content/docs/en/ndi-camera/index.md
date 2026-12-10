---
title: Stream Studio NDI Camera
description: Turn your iPhone into a live camera for OBS, vMix, Zoom and more, over NDI®, a browser link or RTSP.
sidebar:
  label: Overview
---

**Stream Studio NDI Camera** turns your iPhone into a wireless live camera. Your computer receives the image over your local network, with no cable and no capture card. Use it in OBS Studio, vMix, Wirecast, TriCaster, Zoom, Teams, Meet, VLC, or simply in a web browser.

:::note[Screenshot]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
Screenshot coming soon.
:::

## Three ways to receive the image

The app sends the image in three ways **at the same time**. Pick the one that suits your software.

| | Browser link (WebRTC) | NDI® | RTSP |
|---|---|---|---|
| **Address** | `http://IP:8080` | Shown by name, e.g. « Stream Studio Cam A1B » | `rtsp://IP:8554/preview` |
| **Install on the computer** | Nothing | Built into vMix, Wirecast, TriCaster. OBS needs the DistroAV plugin + NDI Runtime. Zoom/Teams/Meet need NDI Tools. | Nothing (VLC or your encoder) |
| **Delay (latency)** | Low | Lowest | Higher (depends on the player) |
| **Tally light** | No | Yes (red / green border) | No |
| **Network needed** | A few Mbit/s | About 45 Mbit/s (720p), 100 Mbit/s (1080p), 400 Mbit/s (4K) per receiver | A few Mbit/s |
| **Best for** | OBS, any browser, quick setups | Multi-camera productions, vMix, TriCaster | VLC, hardware encoders, recorders |

:::tip[Not sure? Start with the browser link]
It works everywhere with nothing to install and needs little bandwidth. You can switch to NDI later.
:::

## What you need

- An iPhone with **Stream Studio NDI Camera** installed.
- A computer (or tablet, or TV box) on the **same network** as the iPhone:
  - the same Wi-Fi network (5 GHz is best), **or**
  - a **USB-C Ethernet adapter** plugged into the iPhone and a cable to your router. This is the most reliable option.
- When the app asks, allow **Camera**, **Local network** and (optionally) **Microphone**. Without the local network permission, your computer cannot find the iPhone.

## Quick start in 2 minutes

1. Open the app. The first time, choose **where you want to see your iPhone** (OBS Studio; vMix, Wirecast, TriCaster; Zoom, Teams, Meet; or VLC or another RTSP player) and accept the permissions.
2. Connect the iPhone and the computer to the same Wi-Fi network.
3. Tap the big **Live** button at the bottom of the screen. The badge at the top shows **LIVE** and your camera name.
4. A **Connect your software** card appears with the exact steps and the link for the software you chose. Follow it:
   - **OBS**: add a Browser source with the link `http://IP:8080`. See [OBS Studio](/en/ndi-camera/obs/).
   - **vMix, Wirecast, TriCaster**: add an NDI input. See [vMix, Wirecast, TriCaster](/en/ndi-camera/vmix-wirecast-tricaster/).
   - **Zoom, Teams, Meet**: use NDI Webcam. See [Zoom, Teams, Meet](/en/ndi-camera/zoom-teams-meet/).
   - **VLC**: open the RTSP link. See [RTSP and VLC](/en/ndi-camera/rtsp-vlc/).
5. As soon as your software connects, the badge shows **1 connected**. You're live!

:::tip
Tap the share icon next to a link to send it to your computer (AirDrop, Messages, email…). It's faster than typing an IP address.
:::

## Find your links later

The links are always in **General settings → Browser pages**:

- **OBS / browser preview**: `http://IP:8080`
- **Remote control**: `http://IP:8080/control`

`IP` is your iPhone's address on the local network, for example `192.168.1.42`. The app fills it in for you.

## The main screen at a glance

- **Top left**: status. **Ready · « name »** before the live; **LIVE · name**, the number of receivers and the network pill during the live.
- **Top right**: the **?** button opens this help.
- **Bottom bar**: mute the microphone, grid, torch · **Live** button · zoom −, zoom +, switch camera.
- **Panel chips** above it: **Camera**, **Audio**, **Exposure**, **Zoom**, **Focus**, **Look**, **Assist**, **Teleprompter** and **General settings**.

## Next steps

- [Camera settings](/en/ndi-camera/camera-settings/): resolution, frame rate, exposure, focus.
- [Remote control](/en/ndi-camera/remote-control/): control the iPhone from a tablet or another phone.
- [Network](/en/ndi-camera/network/): get a smooth image without dropped frames.
- [Troubleshooting](/en/ndi-camera/troubleshooting/): camera not found, black image, flicker…
