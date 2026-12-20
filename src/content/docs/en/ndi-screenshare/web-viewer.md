---
title: Web Viewer (Android)
description: Watch your Android phone's stream in any web browser or in an OBS Browser source, with a private link. No NDI® needed.
---

:::note[Android only]
The Web Viewer is available in **NDI ScreenShare for Android**. It doesn't exist on iPhone and iPad: there, use NDI® ([OBS Studio](/en/ndi-screenshare/obs/), [vMix and Wirecast](/en/ndi-screenshare/vmix-wirecast/)).
:::

The **Web Viewer** shows your stream in a web browser, at the same time as NDI. Nothing to install: it works in Chrome, Edge, Safari or Firefox on a computer, a tablet or another phone, and in an **OBS Browser source**. It's handy when NDI isn't available, or to show the stream to someone in the room.

## Your private link

The **Web Viewer** card in the app shows your link, for example:

```text
http://192.168.1.42:8080/?k=Ab3dEf…
```

- `192.168.1.42` is the phone's address on your Wi-Fi.
- `8080` is the Web Viewer port.
- `?k=…` is your **private key**. **Private link: only people with this link can watch.** Without the key, the browser only shows **Access key required**.

The link works while you are streaming. It stays the same from one session to the next, so you can save it in OBS or as a bookmark. If the phone gets a new address on the network (new Wi-Fi, router restart), the beginning of the link changes: copy it again.

:::tip[Keep the key]
Always copy the **full** link with the **Copy** button. Don't remove the end `?k=…`.
:::

## Watch in a browser

1. On the phone, start streaming (**Start Streaming**).
2. In the **Web Viewer** card, tap **Copy** and send the link to the computer (email, messaging…), or type it.
3. Open the link in a browser on a device on the **same Wi-Fi network**.
4. The picture appears. If the browser shows **▶ Click to Play**, click it (browsers sometimes block playback with sound until you click).

The card shows how many viewers are connected (**1 viewer connected**), and the **Web viewers** counter appears under the preview. Up to **4 viewers** can watch at the same time.

## Use it in OBS (without NDI)

1. Under **Sources**, click **+** and choose **Browser**.
2. In **URL**, paste the full link.
3. Set **Width** and **Height** to match the stream: **1920 × 1080** in landscape and for Photos and PDF, **1080 × 1920** for the screen or camera in portrait.
4. Tick **Control audio via OBS** to get the sound in OBS.
5. Click **OK**.

The same link works in vMix as a **Web Browser** input.

## Make a new link

Gave the link to someone and want to cut them off? Stop streaming, then tap **New link** in the Web Viewer card. The old link stops working. (**New link** is disabled while you're streaming.) Remember to update the URL in OBS.

## Web Viewer or NDI?

| | Web Viewer | NDI® |
|---|---|---|
| **Install on the computer** | Nothing | DistroAV + NDI Runtime for OBS; nothing for vMix, Wirecast |
| **Works in** | Any browser, OBS Browser source, vMix Web Browser | OBS (with DistroAV), vMix, Wirecast, NDI Tools… |
| **Network** | Lighter (compressed video) | Needs more bandwidth |
| **Delay** | Low | Lowest |
| **Viewers** | Up to 4 | Several NDI receivers |

## If it doesn't work

- **Connect your phone to Wi-Fi to get the Web Viewer link.** The phone isn't on Wi-Fi: the Web Viewer only works on a local network.
- **Access key required**: the link was cut. Copy the full link again from the app.
- **Disconnected. Reconnecting...**: streaming was stopped, or the phone lost the Wi-Fi. Start streaming again; the page reconnects by itself.
- The page doesn't load at all: check that the computer is on the **same Wi-Fi** and that the network doesn't isolate devices (guest Wi-Fi). See [Troubleshooting](/en/ndi-screenshare/troubleshooting/).
