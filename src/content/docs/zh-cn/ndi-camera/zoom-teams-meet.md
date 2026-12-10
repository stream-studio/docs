---
title: Zoom、Teams、Meet
description: 借助免费的 NDI® Tools，在 Zoom、Microsoft Teams 或 Google Meet 中把 iPhone 当作网络摄像头使用。
---

视频会议应用只接受网络摄像头。要把 iPhone 的 NDI® 视频流变成网络摄像头，请在电脑上安装免费的 **NDI Tools**。其中包含 **NDI Webcam**（旧版本中称为 **NDI Virtual Input**），它会创建一个虚拟摄像头。

## 1. 安装 NDI Tools（仅需一次）

1. 在电脑上，从 [ndi.video/tools](https://ndi.video/tools/) 下载免费的 **NDI Tools**。提供 Windows 版和 Mac 版。
2. 安装后，如有提示请重启电脑。

:::tip
在应用中，**连接您的软件** 卡片里有一个 **把安装链接发送到我的电脑** 按钮：它会把 NDI Tools 的下载链接发送到您的电脑。
:::

## 2. 连接 iPhone

1. 让 iPhone 和电脑连接到**同一个 Wi-Fi 网络**（最好是 5 GHz）。
2. 在 iPhone 上轻点 **直播** 按钮。
3. 在电脑上打开 **NDI Webcam**，选择您的 iPhone，例如 « Stream Studio Cam A1B »。
4. 在 Zoom、Teams 或 Meet 中打开视频设置，选择 **NDI Webcam** 作为摄像头。

:::note[截图]
<!-- SCREENSHOT: NDI Webcam source selection with the iPhone, and Zoom video settings with "NDI Webcam" selected -->
截图即将推出。
:::

## 声音

在通话中，您可以继续使用电脑的麦克风，也可以使用 iPhone 的麦克风。如果使用 iPhone 的声音，请在通话应用的音频设置中选择对应的 NDI 音频设备。请参阅[音频](/zh-cn/ndi-camera/audio/)。

## 建议

- **镜像**：视频会议应用通常会镜像显示您自己的预览画面，但其他人看到的是正常方向的您。应用的 **直播中镜像前置摄像头** 设置位于[相机设置](/zh-cn/ndi-camera/camera-settings/#镜像)中。
- **以最佳状态出镜**：试试 **风格** 面板（色温、磨皮）。请参阅[风格与 LUT](/zh-cn/ndi-camera/looks-and-luts/)。
- **注意散热**：长时间通话可能会让 iPhone 发热。请接通电源并取下保护壳。请参阅[故障排除](/zh-cn/ndi-camera/troubleshooting/#iphone-发热或耗电快)。

:::tip[已经在用 OBS？]
您也可以通过[浏览器来源](/zh-cn/ndi-camera/obs/)将 iPhone 添加到 OBS，然后在 OBS 中点击 **启动虚拟摄像机**，并在通话中选择 **OBS Virtual Camera**。无需 NDI Tools。
:::
