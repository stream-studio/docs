---
title: OBS Studio
description: Show your iPhone in OBS Studio with a Browser source (recommended, nothing to install) or with NDI®.
---

There are two ways to get your iPhone into OBS Studio. We recommend the **Browser source**: there is nothing to install and it works on any network. If you need the lowest delay or a tally light, use [NDI®](#you-prefer-ndi) instead.

## Recommended: Browser source

### Before you start

- The iPhone and the computer are on the **same Wi-Fi network** (or the iPhone uses a USB-C Ethernet adapter).
- Stream Studio NDI Camera is **open** on the iPhone.

### Steps

1. On the iPhone, tap **Live**. The **Connect your software** card shows your link, for example `http://192.168.1.42:8080`.
   You can also find it any time in **General settings → Browser pages → OBS / browser preview**.
2. In OBS, under **Sources**, click **+** and choose **Browser**. Give it a name (for example "iPhone") and click **OK**.
3. In **URL**, paste the link from the app.
4. Set **Width** and **Height** to match the resolution chosen in the app:

   | Resolution in the app | Width | Height |
   |---|---|---|
   | 720p (default) | 1280 | 720 |
   | 1080p | 1920 | 1080 |
   | 4K | 3840 | 2160 |

   The app's card shows the exact values for your current resolution. If you film in **portrait**, swap width and height (for example 720 × 1280).
5. Tick **Control audio via OBS** to get the iPhone's sound in OBS.
6. Click **OK**. The image appears.

:::note[Screenshot]
<!-- SCREENSHOT: OBS Browser source properties with URL http://IP:8080, width 1280, height 720 and "Control audio via OBS" ticked -->
Screenshot coming soon.
:::

:::tip[The image appears on its own]
You can add the Browser source **before** starting the live. OBS shows black until you tap **Live**, then the image appears automatically. If you stop and restart the live, it comes back by itself. No need to refresh.
:::

Inside OBS, the page shows **no text** on top of your image (no "Connecting…" message): you only see black while waiting, then your camera.

:::tip[Send the link to your computer]
Next to the link in the app, tap the copy icon, or the share icon to send it by AirDrop, Messages or email.
:::

### Good to know

- The link stays the same as long as your iPhone keeps the same address on the network. If the address changes (new Wi-Fi, router restart), update the URL in the source properties.
- Keep the app **open and in the foreground** on the iPhone.
- If the sound is missing, check that **Control audio via OBS** is ticked and that the source isn't muted in the **Audio Mixer**. See [Audio](/en/ndi-camera/audio/).

## You prefer NDI®?

:::tip[Step-by-step tutorial]
Screenshots, animations and troubleshooting for NDI in OBS: [Tutorial: NDI Camera in OBS Studio](/en/ndi-camera/tutorial-obs/).
:::


NDI is a professional video-over-network standard. In OBS it needs a little more setup.

**Pros**

- The **lowest delay**.
- The **tally light**: a red border on the iPhone when your camera is on air, green when it's in preview. Handy for multi-camera.
- Ideal for [multi-camera](/en/ndi-camera/multicam/) setups.

**Cons**

- Two free installs on the computer: the **DistroAV** plugin and the **NDI Runtime**.
- A **fast network**: about 45 Mbit/s in 720p, 100 Mbit/s in 1080p and 400 Mbit/s in 4K. Use 5 GHz Wi-Fi or, better, a cable. See [Network](/en/ndi-camera/network/).

### Steps

1. On the computer, install the **DistroAV** plugin for OBS and the **NDI Runtime** by following the [DistroAV installation guide](https://github.com/DistroAV/DistroAV/wiki/1.-Installation). Restart OBS.
   In the app, the **You prefer NDI®?** section of the help card has a **Send the DistroAV install link to my computer** button.
2. On the iPhone, tap **Live**.
3. In OBS, under **Sources**, click **+** and choose **NDI™ Source**.
4. In **Source name**, select your iPhone, for example « Stream Studio Cam A1B ». Click **OK**.

:::note[Screenshot]
<!-- SCREENSHOT: OBS NDI Source properties with the iPhone selected in "Source name" -->
Screenshot coming soon.
:::

:::tip
The name shown in OBS is the **Device Name** in **General settings**. Give it a clear name like "iPhone – Wide shot", especially if you use several iPhones.
:::

If the iPhone doesn't appear in the list, see [Camera not found](/en/ndi-camera/troubleshooting/#camera-not-found-in-obs-vmix-or-zoom).
