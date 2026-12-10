---
title: RTSP and VLC
description: Watch or record your iPhone with VLC, ffplay or a hardware encoder using the RTSP link.
---

RTSP is a standard video link understood by many players, encoders and recorders. Stream Studio NDI Camera provides it in addition to NDI® and the browser link, with **nothing to install**.

## Your RTSP link

```
rtsp://IP:8554/preview
```

`IP` is your iPhone's address, for example `rtsp://192.168.1.42:8554/preview`. When the live is on and no receiver is connected yet, the **Connect your software** card shows the full link (if you chose "VLC or another RTSP player" when you first opened the app, it's shown in large type and you can select it to copy).

:::note
The RTSP link works **only while the live is on**. Tap **Live** first.
:::

## Open it in VLC

1. On the iPhone, tap **Live**.
2. In VLC, choose **Media → Open Network Stream** (on Mac: **File → Open Network**).
3. Paste the RTSP link and click **Play**.

:::note[Screenshot]
<!-- SCREENSHOT: VLC "Open Network Stream" dialog with rtsp://IP:8554/preview -->
Screenshot coming soon.
:::

## Open it with ffplay

If you have FFmpeg installed:

```sh
ffplay rtsp://192.168.1.42:8554/preview
```

For a lower delay, you can reduce buffering:

```sh
ffplay -fflags nobuffer -flags low_delay rtsp://192.168.1.42:8554/preview
```

## Encoders, recorders and other software

Most hardware encoders, recorders, video walls and NVR/security software accept an RTSP URL as a source. Paste the same link in their "RTSP", "IP camera" or "network stream" input.

## Tips

- RTSP uses little bandwidth (compressed H.264 video, a few Mbit/s), so it works well on ordinary Wi-Fi.
- Players buffer RTSP, so the delay is higher than with NDI or the browser link. Use NDI or the browser if you need low latency.
- If the player shows an error right after you start the live, wait a few seconds and try again. See [RTSP won't start](/en/ndi-camera/troubleshooting/#rtsp-503-error-or-slow-start).
- The resolution follows the app setting (720p by default). See [Camera settings](/en/ndi-camera/camera-settings/#resolution).
