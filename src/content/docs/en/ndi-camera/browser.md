---
title: Watch in a browser
description: Watch your iPhone camera in any web browser on the same network, and share the link.
---

Any device on the same network can watch your iPhone in a web browser: a computer, a tablet, another phone, a smart TV. No app, no plugin. This also works without NDI®.

## Open the page

1. On the iPhone, tap **Live**.
2. On the other device, open a browser (Chrome, Safari, Edge, Firefox…) and go to the link shown in the app, for example:

   ```
   http://192.168.1.42:8080
   ```

   You'll find it in the **Connect your software** card during the live, and any time in **General settings → Browser pages → OBS / browser preview**.
3. The image appears full screen.

:::note[Screenshot]
<!-- SCREENSHOT: the browser page showing the iPhone camera full screen -->
Screenshot coming soon.
:::

## What you may see on the page

| Message | Meaning |
|---|---|
| **Connecting…** | The page is looking for the iPhone. |
| **Waiting for the live to start…** | The iPhone is found but the live isn't on yet. The image appears by itself when you tap **Live**. |
| **Camera offline · reconnecting…** | The page can't reach the iPhone (app closed, different network…). It keeps retrying. |
| **▶ Play** button | Your browser blocked autoplay with sound. Click **Play**. |

You can open the page **before** starting the live: it waits and connects automatically.

## Share the link

- In **General settings → Browser pages**, tap the share icon next to **OBS / browser preview** to send the link by AirDrop, Messages, email…
- The link only works for devices on the **same local network** as the iPhone. It is not a public internet link.
- Several browsers can watch at the same time. Each viewer uses a little upload bandwidth on the iPhone, so keep it to a few.

:::tip[Check the reception]
During the live, tap the network pill at the top of the screen. The **Browser viewers (WebRTC)** section shows the number of viewers, the latency, packet loss and jitter.
:::

## Hide the text for a clean display

In OBS the page never shows text. In another browser (for example to display the camera on a TV or a video wall), add `?clean` to the link to hide the status messages:

```
http://192.168.1.42:8080/?clean
```

## Related

- Show the page in OBS: [OBS Studio](/en/ndi-camera/obs/).
- Control the camera from a browser: [Remote control](/en/ndi-camera/remote-control/).
