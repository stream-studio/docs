---
title: Remote control
description: Control your iPhone camera from a tablet, a second phone or a computer with the /control page.
---

Once your iPhone is on its tripod, you don't need to touch it. Open the **remote control page** on any device on the same network and control everything from there.

## Open the remote control

1. Open Stream Studio NDI Camera on the iPhone (the live doesn't need to be on).
2. On a tablet, another phone or a computer **on the same network**, open the link shown in **General settings → Browser pages → Remote control**, for example:

   ```
   http://192.168.1.42:8080/control
   ```

   During the live, it's also shown in the **Connect your software** card.

:::note[Screenshot]
<!-- SCREENSHOT: the remote control page on a phone, with the preview, ON AIR badge, battery and the controls -->
Screenshot coming soon.
:::

:::tip[Add it to your home screen]
On an iPad or iPhone, open the page in Safari, tap **Share → Add to Home Screen**. It opens like an app, full screen.
:::

## What you can do

### Live and status

- **Start live / Stop live**. Stopping asks for confirmation (**Stop the live?**) to avoid accidents.
- **Badge** next to the camera name: **OFF**, **LIVE**, **ON AIR** (tally red), **PREVIEW** (tally green) or **PAUSED** (camera interrupted, for example by a phone call).
- **Battery** level, with a ⚡ when charging.
- **NDI**: number of NDI® receivers. **Browsers**: number of browser viewers.
- **Quality**: the current resolution (720p, 1080p, 4K).
- **Temp.**: the iPhone's temperature state (**OK**, **Warm**, **Hot**, **Critical**).

### Preview

A live preview of the camera, with a red or green border matching the tally. It starts with the live (**Live is off · the preview starts with the live**). Untick **Show preview** at the bottom to save battery and bandwidth.

### Camera

- **⇄ Camera**: switch between the front and back cameras.
- **Torch**: turn the light on or off (when the camera has one).
- **Mic**: mute or unmute the microphone (**Mic on** / **Mic off**).
- **Lens**: choose the lens (wide, ultra wide, telephoto… depending on your iPhone).
- **Zoom** slider.
- **Exposure** slider (brightness, in Auto mode) and **Exposure mode**: **Auto**, **Lock** or **Manual**. In Manual, set the **ISO** and **Shutter** speed.
- **Focus**: **Auto**, **Lock** or **Manual** with a slider.
- **White balance**: a temperature slider in Kelvin (2500 K to 9000 K) and an **Auto** button.

### Look

- **Look** presets: Natural, Vivid, Warm, Cool, Film, B&W, Noir.
- **LUT**: choose one of the LUTs imported on the iPhone, or **None**.
- **Skin smoothing**.

### Video

- **Frame rate**: 25, 30, 50 or 60 fps.
- **Stabilization**: Off, Standard or Cinematic.
- **HDR**, **Mirror front** and **Center Stage** (when your iPhone supports them).

All these settings are explained in [Camera settings](/en/ndi-camera/camera-settings/) and [Looks and LUTs](/en/ndi-camera/looks-and-luts/).

## Tips

- Use a **tablet or a second phone** as a remote: it fits next to your computer or in your hand on set.
- The device must be on the **same network** as the iPhone. If you see **Camera unreachable · reconnecting…**, check the Wi-Fi and that the app is open on the iPhone.
- Several people can open the remote control at the same time. Every change is shown to all of them.
- Changes made on the iPhone also appear on the remote control page.
- Keep the app in the foreground on the iPhone. If the app goes to the background while the live is off, the page disconnects until you open the app again.
