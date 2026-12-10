---
title: Multi-camera
description: Use several iPhones at once with unique names and the tally light.
---

Use several iPhones as a multi-camera setup: a wide shot, a close-up, an overhead view… Each iPhone runs Stream Studio NDI Camera and appears as its own source.

## 1. Give each iPhone a unique name

Open **General settings → Device Name** on each iPhone and give it a clear, different name, for example:

- `Cam 1 – Wide`
- `Cam 2 – Host`
- `Cam 3 – Table`

This is the name shown in OBS, vMix, Zoom and NDI® tools. New installs already get a unique name (« Stream Studio Cam » followed by 3 characters), but a clear name saves time on set.

## 2. Choose how to connect

| | NDI | Browser link |
|---|---|---|
| **Find the cameras** | By name, in your software's NDI list | One link per iPhone (each has its own IP address) |
| **Tally light** | Yes | No |
| **Network** | Heavy: about 45 / 100 / 400 Mbit/s per camera in 720p / 1080p / 4K | Light: a few Mbit/s per camera |
| **Best for** | vMix, TriCaster, OBS with DistroAV, on a cabled or strong 5 GHz network | OBS on an ordinary Wi-Fi |

:::caution[Add up the bandwidth]
With NDI, three iPhones in 1080p need about 300 Mbit/s on the same network. Use 720p, 5 GHz Wi-Fi, or [USB-C Ethernet adapters](/en/ndi-camera/network/#the-most-reliable-option-a-usb-c-ethernet-adapter).
:::

## 3. Use the tally light

With NDI, when your software sends tally:

- a **red border** on the iPhone (and **On air** in the badge) means this camera is **live on the program output**;
- a **green border** means it's in **preview**, ready to be switched to.

The person on camera knows which iPhone to look at. The [remote control page](/en/ndi-camera/remote-control/) shows the same state (**ON AIR** / **PREVIEW**).

## Tips

- Set the **same frame rate** on every iPhone (25/50 fps in 50 Hz countries, 30/60 fps in 60 Hz countries).
- Match the colors: fixed white balance, locked exposure and the same look. See [Looks and LUTs](/en/ndi-camera/looks-and-luts/#match-several-cameras).
- Open one [remote control](/en/ndi-camera/remote-control/) tab per iPhone on a computer or tablet to adjust all cameras from one place.
- Plug every iPhone into power for long sessions.
