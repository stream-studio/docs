---
title: Network
description: The network indicator, how much bandwidth each mode needs, Wi-Fi tips and using a USB-C Ethernet adapter.
---

Your image travels over your local network. A good network means a smooth image; a saturated one means dropped frames and freezes.

## The network indicator

During the live, a **network pill** appears next to the **LIVE** badge. It shows:

- **how the stream leaves the iPhone**: **Wi-Fi**, **USB-C cable** or **Personal hotspot**;
- the current **upload speed**, for example **Wi-Fi · 42 Mbit/s**.

Its color tells you how well the network keeps up with NDI®:

| Color | Meaning |
|---|---|
| Grey | No NDI receiver yet: nothing to measure. |
| Green | **The connection keeps up with the stream.** |
| Orange | **The connection is limited: some images may be dropped.** |
| Red | **The connection is saturated: images are being dropped.** Lower the resolution or use a cable. |

When the network is saturated, a red banner appears: **Network saturated: images are dropped. Switch to 720p**. Tap it to switch to 720p in one tap.

:::note
The indicator measures the NDI stream. Browser and RTSP use much less bandwidth and rarely saturate the network.
:::

## Network details

Tap the pill to open the **Network** sheet:

- **The stream goes through**: Wi-Fi, USB-C cable or Personal hotspot.
- **Sent**: what the iPhone is actually sending.
- **Needed by NDI®**: what NDI should be sending. If **Sent** is far below **Needed**, the network can't keep up.
- **Browser viewers (WebRTC)**: number of **Viewers**, **Latency**, **Packet loss** and **Jitter** for people watching in a browser or an OBS Browser source.
- **Resolution**: change it right here, even during the live.
- **Tips** to improve the connection.

:::note[Screenshot]
<!-- SCREENSHOT: the Network sheet with "The stream goes through: Wi-Fi", Sent, Needed by NDI and the Resolution picker -->
Screenshot coming soon.
:::

## How much bandwidth?

| Resolution | NDI® (per receiver) | Browser / RTSP |
|---|---|---|
| 720p | about **45 Mbit/s** | a few Mbit/s |
| 1080p | about **100 Mbit/s** | a few Mbit/s |
| 4K | about **400 Mbit/s** | a few Mbit/s |

NDI sends a lightly compressed, very high-quality image: that's why it's fast and sharp but heavy. **Each NDI receiver** gets its own copy: two computers receiving the iPhone in NDI need twice the bandwidth.

The browser link and RTSP send compressed H.264 video, which needs only a few Mbit/s.

## Wi-Fi tips

- Use **5 GHz Wi-Fi** (or Wi-Fi 6/6E) rather than 2.4 GHz. On many routers, the 5 GHz network has "5G" or "5GHz" in its name.
- Stay **close to the router**, with no walls in between.
- Connect the **computer to the router with a cable**: only the iPhone is then on Wi-Fi.
- Avoid busy networks (other people streaming or downloading).
- If images freeze, lower the resolution to **720p**.

## The most reliable option: a USB-C Ethernet adapter

On iPhones with a USB-C port, plug in a **USB-C Ethernet adapter** and connect it to your router or switch with a cable. The stream then goes through the cable: no Wi-Fi drops, enough bandwidth for 1080p and 4K over NDI.

:::tip
Choose an adapter with power pass-through (a USB-C port for charging) so you can charge the iPhone during long lives.
:::

### How to know NDI goes through the cable

Start the live and look at the network pill: it shows **USB-C cable**. In the **Network** sheet, **The stream goes through** shows **USB-C cable** too.

If it still says **Wi-Fi**, turn off Wi-Fi on the iPhone (Control Center) so everything uses the cable. The links shown in the app (`http://IP:8080`, RTSP) then use the cable's address.

## Personal hotspot

If there's no Wi-Fi, you can turn on **Personal Hotspot** on the iPhone and connect the computer to it. The pill shows **Personal hotspot**. Fine for the browser link or RTSP; NDI in 1080p or 4K may be too heavy.
