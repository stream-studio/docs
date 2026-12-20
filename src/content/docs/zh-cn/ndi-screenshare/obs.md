---
title: OBS Studio
description: 借助免费的 DistroAV 插件，将手机的屏幕、摄像头、照片或 PDF 作为 NDI® 来源添加到 OBS Studio；在 Android 上也可以使用 Web Viewer。
---

OBS Studio 本身无法接收 NDI®：它需要免费的 **DistroAV** 插件（原名 *obs-ndi*）和 **NDI Runtime**。只需安装一次，之后您的手机就会像其他来源一样出现在 OBS 中。

```text
Phone (ScreenShare)  ──Wi-Fi──▶  Router  ──Wi-Fi or cable──▶  Computer (OBS + DistroAV)
```

在 Android 上，您也可以不用 NDI，而是在浏览器来源中使用 [Web Viewer](/zh-cn/ndi-screenshare/web-viewer/) 链接（见下文）。

## 1. 安装 DistroAV 和 NDI Runtime

1. 按照适用于您系统（Windows、macOS 或 Linux）的 [DistroAV 安装指南](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) 操作。它会安装插件，并告诉您如何获取 **NDI Runtime**。
2. 重启 OBS。
3. 检查：点击 **来源** 下方的 **+** 时，列表中应出现 **NDI™ Source**。

:::caution[Windows 防火墙]
OBS 首次接收 NDI 时，Windows 可能会询问是否允许其访问网络。请允许其在**专用网络**上通信，并确保您的 Wi-Fi 被设置为**专用**网络，而不是公用网络。
:::

## 2. 在手机上开始共享

- **iPhone 和 iPad**：选择一个来源（例如 **屏幕**）并轻点 **开始**，然后在 iOS 面板中轻点 **开始直播**。对于摄像头、照片和 PDF，请轻点 **启动摄像头**、**开始照片** 或 **开始 PDF**。
- **Android**：在底部栏中选择一个来源，然后轻点 **Start Streaming**。

手机和电脑必须连接在**同一个 Wi-Fi 网络**。

## 3. 在 OBS 中添加 NDI 来源

1. 在 **来源** 中点击 **+**，选择 **NDI™ Source**。为其命名（例如“手机”），然后点击 **确定**。
2. 在 **Source name** 中选择您的手机：
   - iPhone 和 iPad：« 设备名称 (Screenshare) »
   - Android：« 设备名称 (Android Screen) »
3. 点击 **确定**。画面随即出现，应用的 **NDI 接收端** 会显示 **1**。

声音（应用的声音、麦克风）会随 NDI 来源一起传送。请确认该来源在 OBS 的 **混音器** 中未被静音。

:::tip[只需添加一次来源]
把 NDI 来源留在场景中即可。手机未共享时 OBS 不显示任何内容，一旦重新开始，画面就会恢复，无论是哪种来源（屏幕、摄像头、照片或 PDF）。
:::

:::tip[调整画面大小]
右键点击该来源，然后选择 **变换 → 适配屏幕**。竖屏共享的手机画面较窄：可以把它放在场景的一侧，或在 Android 上以 **Landscape**（横屏）共享。
:::

## 没有 NDI？使用 Web Viewer（Android）

在 Android 上，应用还会提供一个私密的 **Web Viewer** 链接，例如 `http://192.168.1.42:8080/?k=…`。在 OBS 中：

1. 在 **来源** 中点击 **+**，选择 **浏览器**。
2. 在 **URL** 中粘贴从应用复制的完整链接（包括结尾的 `?k=…`）。
3. 将 **宽度** 设为 1920、**高度** 设为 1080（竖屏推流则为 1080 × 1920）。
4. 勾选 **通过 OBS 控制音频**，即可在 OBS 中获取声音。

详情请参阅 [Web Viewer](/zh-cn/ndi-screenshare/web-viewer/)。iPhone 和 iPad 上没有 Web Viewer。

## 列表中没有出现来源？

- 手机上是否已开始共享？
- 是否在同一个 Wi-Fi 网络，且未启用客户端隔离（访客网络）？
- 防火墙：是否允许 OBS 在专用网络上通信？
- 在 iPhone 和 iPad 上：是否已在 iOS **设置** 中为 ScreenShare 允许 **本地网络**？

完整检查清单：[故障排除](/zh-cn/ndi-screenshare/troubleshooting/)。
