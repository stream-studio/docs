---
title: Camera settings
description: Resolution, frame rate, exposure, focus, white balance, lenses, stabilization, HDR, mirror and orientation.
---

Most settings are in two places:

- the **panel chips** above the bottom bar (**Camera**, **Exposure**, **Zoom**, **Focus**…): tap a chip to open its panel, tap it again to close it;
- **General settings** (the gear chip): resolution, frame rate and video options.

Everything can also be changed from the [remote control page](/en/ndi-camera/remote-control/).

## Resolution

**General settings → Resolution** (also available by tapping the network pill during the live):

| Option | When to use it |
|---|---|
| **720p · recommended** (default) | Works on most Wi-Fi networks. |
| **1080p · fast 5 GHz Wi-Fi** | Sharper, needs a fast 5 GHz Wi-Fi. |
| **4K · USB-C cable recommended** | Sharpest, best with a USB-C Ethernet adapter. Only offered when the current lens supports 4K. |

The resolution applies to every output (NDI®, browser and RTSP). Higher resolutions mostly matter for NDI, which needs a lot of bandwidth. See [Network](/en/ndi-camera/network/).

:::tip
If you use the [OBS Browser source](/en/ndi-camera/obs/), set its width and height to match: 1280 × 720, 1920 × 1080 or 3840 × 2160.
:::

## Frame rate and flicker

**General settings → Video → Frame rate**: **25**, **30** (default), **50** or **60 fps**.

Lights powered by mains electricity pulse at the mains frequency. If the frame rate doesn't match, you may see **flicker** or bands rolling through the image.

| Where you are | Mains | Choose |
|---|---|---|
| Europe, Africa, most of Asia, Australia | 50 Hz | **25** or **50 fps** |
| North America, parts of South America, Japan (east: 50 Hz, west: 60 Hz) | 60 Hz | **30** or **60 fps** |

50 and 60 fps give smoother motion but use more battery and bandwidth. If the current lens can't reach the rate you chose, the app says **This camera is limited to … fps at this resolution.**

## Exposure

Tap the **Exposure** chip. Three modes:

- **Auto**: the iPhone adjusts the brightness by itself. Use the ruler to make the image brighter or darker (**Brightness** from −3 to +3 EV).
- **Lock**: freezes the current exposure. The brightness no longer changes when someone walks in front of the camera. Great for a fixed shot.
- **Manual**: set the **ISO** (sensitivity) with the slider and choose a **Shutter** speed (1/25 to 1/2000 s). When you switch to Manual, the app starts from the current automatic values, so the image doesn't jump.

:::tip[Shutter speed and flicker]
Under 50 Hz lighting, use **1/50** or **1/100**. Under 60 Hz lighting, use **1/60** or **1/120**. Raise the ISO if the image is too dark, but higher ISO means more noise.
:::

Only shutter speeds compatible with the frame rate are offered: at 50 fps, for example, 1/25 isn't available.

Exposure and focus go back to **Auto** each time you open the app.

## Focus

Tap the **Focus** chip:

- **Auto**: the iPhone keeps the subject sharp. **Tap the image** to focus on a specific point.
- **Lock**: focus stays at the current distance. Useful when people move in front of a fixed subject (a product, a whiteboard).
- **Manual**: set the focus distance with the ruler.

Turn on **Focus peaking** in the **Assist** panel to see what's sharp. See [Image assists](/en/ndi-camera/assists/).

## White balance

White balance makes whites look white under any light.

- By default the iPhone adjusts it **automatically**.
- On the [remote control page](/en/ndi-camera/remote-control/), use the **White balance** slider to fix a temperature between 2500 K (warm light, tungsten) and 9000 K (shade, cool light), and the **Auto** button to go back to automatic.
- To make the image a bit warmer or cooler, you can also use the **Warmth** slider in the **Look** panel. See [Looks and LUTs](/en/ndi-camera/looks-and-luts/).

:::tip
For multi-camera shoots, set the same fixed white balance on every iPhone so the colors match.
:::

## Lenses and zoom

- **Camera** chip → **Lens**: choose between the lenses of your iPhone (wide, ultra wide, telephoto… depending on the model).
- **Switch camera** button (bottom right): front ↔ back camera.
- **Zoom**: use the **Zoom −** / **Zoom +** buttons, or the **Zoom** chip for a precise ruler.
- **Torch** button: turns on the iPhone's light (back camera).

## Center Stage

On iPhones with a compatible front camera, the **Camera** panel shows **Center Stage (keeps you framed)**. When it's on, the camera follows you and keeps you in the frame as you move.

## Stabilization

**General settings → Video → Stabilization**: **Off** (default), **Standard** or **Cinematic**.

Stabilization smooths out shaky handheld shots but **adds a little delay** and crops the image slightly. On a tripod, leave it **Off**.

## HDR

**General settings → Video → HDR video** extends the range between dark and bright areas, for example a person in front of a window. Only available on lenses and resolutions that support it.

## Mirror

**General settings → Video → Mirror the front camera in the stream** (on by default). When on, the front camera image is sent like a mirror, as you see yourself on the iPhone. Turn it off if text behind you (a sign, a book title) must read correctly.

## Orientation

**General settings → Video → Orientation**:

- **Automatic**: the stream follows the iPhone's orientation when you start the live.
- **Always landscape** or **Always portrait**: the app stays in that orientation.

Once the live has started, the orientation is **locked**: the stream doesn't flip if you tilt the iPhone or lay it flat. To change it, stop the live, rotate the iPhone, and start again.

## Camera name

**General settings → Device Name** is the name shown in OBS, vMix, Zoom and NDI tools. Give each iPhone a different name for multi-camera. See [Multi-camera](/en/ndi-camera/multicam/).
