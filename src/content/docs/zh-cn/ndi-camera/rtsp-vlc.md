---
title: RTSP 与 VLC
description: 通过 RTSP 链接，用 VLC、ffplay 或硬件编码器观看或录制 iPhone 画面。
---

RTSP 是一种标准的视频链接，许多播放器、编码器和录像机都支持。除了 NDI® 和浏览器链接之外，Stream Studio NDI Camera 还提供 RTSP，**无需安装任何东西**。

## 您的 RTSP 链接

```
rtsp://IP:8554/preview
```

`IP` 是 iPhone 的地址，例如 `rtsp://192.168.1.42:8554/preview`。直播已开始但尚无接收端连接时，**连接您的软件** 卡片会显示完整链接（如果您首次打开应用时选择了“VLC 或其他 RTSP 播放器”，链接会以大号字体显示，并且可以选中复制）。

:::note
RTSP 链接**仅在直播期间**可用。请先轻点 **直播** 按钮。
:::

## 在 VLC 中打开

1. 在 iPhone 上轻点 **直播** 按钮。
2. 在 VLC 中选择 **媒体 → 打开网络串流**（Mac 上为 **文件 → 打开网络**）。
3. 粘贴 RTSP 链接并点击 **播放**。

:::note[截图]
<!-- SCREENSHOT: VLC "Open Network Stream" dialog with rtsp://IP:8554/preview -->
截图即将推出。
:::

## 用 ffplay 打开

如果您已安装 FFmpeg：

```sh
ffplay rtsp://192.168.1.42:8554/preview
```

如需更低的延迟，可以减少缓冲：

```sh
ffplay -fflags nobuffer -flags low_delay rtsp://192.168.1.42:8554/preview
```

## 编码器、录像机和其他软件

大多数硬件编码器、录像机、视频墙以及 NVR/安防软件都接受 RTSP 地址作为来源。将同一链接粘贴到它们的“RTSP”“IP 摄像机”或“网络串流”输入中即可。

## 建议

- RTSP 占用带宽很少（压缩的 H.264 视频，几 Mbit/s），因此在普通 Wi-Fi 下也能很好地工作。
- 播放器会对 RTSP 进行缓冲，所以延迟比 NDI 或浏览器链接更高。如果需要低延迟，请使用 NDI 或浏览器。
- 如果刚开始直播时播放器报错，请等待几秒后重试。请参阅 [RTSP 无法启动](/zh-cn/ndi-camera/troubleshooting/#rtsp-出现-503-错误或启动缓慢)。
- 分辨率跟随应用中的设置（默认 720p）。请参阅[相机设置](/zh-cn/ndi-camera/camera-settings/#分辨率)。
