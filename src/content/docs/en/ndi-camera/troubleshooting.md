---
title: Troubleshooting
description: Solutions to common problems. Camera not found, black image, flicker, heat, RTSP errors and sound.
---

## Camera not found in OBS, vMix or Zoom

Your iPhone doesn't appear in the NDI® source list, or the browser link doesn't load.

1. **Is the live on?** Tap **Live** on the iPhone. NDI and RTSP only work during the live.
2. **Is local network access allowed?** If the app shows **Local network is blocked: your computer cannot see this iPhone. Open Settings**, tap it, then turn on **Local Network** for the app in iOS Settings.
3. **Same network?** The iPhone and the computer must be on the **same Wi-Fi network** (not one on the 2.4 GHz network and the other on a separate guest network, and not on mobile data).
4. **Guest Wi-Fi or public Wi-Fi?** Hotel, office, school and guest networks often use **client isolation**: devices can't see each other. Use another network, a personal router, or the iPhone's personal hotspot.
5. **VPN?** Turn off any VPN on the computer and on the iPhone. A VPN can hide the local network.
6. **Firewall?** On Windows, allow OBS, vMix or NDI Tools on **private networks** when Windows asks. Make sure your Wi-Fi is set as a **Private** network, not Public. On Mac, check **System Settings → Network → Firewall**, and allow **Local Network** access for OBS in **Privacy & Security**.
7. **Try the browser link**: open `http://IP:8080` on the computer. If it works, the network is fine and the issue is with NDI (plugin, NDI Runtime or firewall). If it doesn't, the computer can't reach the iPhone at all.
8. **Restart**: close and reopen the app, and restart OBS / vMix after installing NDI tools.

:::tip
In OBS with NDI, also check that both **DistroAV** and the **NDI Runtime** are installed. See [OBS Studio](/en/ndi-camera/obs/#you-prefer-ndi).
:::

## Black image in the OBS Browser source

- **The live isn't started.** The source stays black until you tap **Live**, then the image appears by itself.
- **Wrong link.** Check the URL in the source properties. It must match **General settings → Browser pages → OBS / browser preview** exactly. The IP address can change if the iPhone reconnects to Wi-Fi.
- **The app is in the background.** Keep Stream Studio NDI Camera open on the iPhone.
- **Refresh the source.** In the source properties, click **Refresh cache of current page**, or open the link in a normal browser to see the status message (**Waiting for the live to start…**, **Camera offline · reconnecting…**).

## The image flickers

Flicker or rolling bands come from lights powered at 50 or 60 Hz.

- Set the **frame rate** to match your mains: **25 or 50 fps** in 50 Hz countries (Europe…), **30 or 60 fps** in 60 Hz countries (North America…).
- In **Manual** exposure, use a shutter speed of **1/50 or 1/100** (50 Hz) or **1/60 or 1/120** (60 Hz).

See [Camera settings](/en/ndi-camera/camera-settings/#frame-rate-and-flicker).

## The image freezes or drops frames

- Look at the network pill. Orange or red means the network can't keep up.
- Lower the resolution to **720p**, use **5 GHz Wi-Fi**, or a **USB-C Ethernet adapter**.
- Consider the [browser link](/en/ndi-camera/obs/) instead of NDI: it needs far less bandwidth.

See [Network](/en/ndi-camera/network/).

## iPhone gets hot or battery drains

Streaming video is demanding. When the iPhone gets too hot, the app shows **Your iPhone is getting hot: remove the case, lower the brightness or move it to a cooler place.** Below 20 % battery (when not charging), it shows **Battery …%: plug in your iPhone.**

- **Plug in** the iPhone for any live longer than a few minutes.
- **Remove the case** so heat can escape.
- Keep it out of direct sunlight and away from hot lights.
- Lower the **resolution** (720p) and **frame rate** (25 or 30 fps).
- Turn off what you don't need: **HDR video**, **Stabilization**, heavy looks.
- On the [remote control page](/en/ndi-camera/remote-control/), **Temp.** shows the temperature state (OK, Warm, Hot, Critical).

## Camera interrupted

**Camera interrupted (call or another app). The stream resumes automatically.** iOS paused the camera, for example during a phone call or when another app used the camera. The stream comes back on its own afterwards.

:::tip
Turn on **Do Not Disturb** or **Airplane mode + Wi-Fi** during important lives to avoid calls.
:::

## RTSP: 503 error or slow start

- RTSP is only available **while the live is on**. Start the live first.
- Right after you start the live, the player may show an error such as **503 Service Unavailable** or take a few seconds before the image appears. Wait a few seconds and open the link again.
- Check the link: `rtsp://IP:8554/preview`, with the IP shown in the app.
- Some players buffer several seconds by default. See [RTSP and VLC](/en/ndi-camera/rtsp-vlc/) for a low-delay ffplay command.

## No sound

- Check that the **microphone button** isn't red (muted).
- Check that the app has **microphone access**: iOS **Settings → Privacy & Security → Microphone**.
- In the **Audio** panel, check the selected **Microphone**, and watch the level meter while you speak.
- **OBS Browser source**: tick **Control audio via OBS**, and check the source isn't muted in the Audio Mixer.
- **Browser**: click **▶ Play** if it appears.
- **AirPods**: make sure they're connected to the iPhone, not to the computer.

See [Audio](/en/ndi-camera/audio/).

## Still stuck?

Tap **General settings → Support** in the app to contact us. Tell us your iPhone model, the software you use (OBS, vMix…), and whether the iPhone uses Wi-Fi or a cable.
