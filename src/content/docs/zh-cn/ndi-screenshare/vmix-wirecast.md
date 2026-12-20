---
title: vMix 和 Wirecast
description: 在 vMix 或 Wirecast 中将手机添加为 NDI® 输入。电脑上无需安装任何东西。
---

vMix 和 Wirecast 原生支持接收 NDI®：电脑上**无需安装任何东西**。您的手机会作为 NDI 来源出现在网络中。

## 开始之前

- 手机和电脑处于**同一网络**（同一个 Wi-Fi；电脑也可以用网线连接到同一台路由器）。
- 已在应用中开始共享：
  - **iPhone 和 iPad**：轻点 **开始**，然后在 iOS 面板中轻点 **开始直播**（屏幕），或轻点 **启动摄像头**、**开始照片**、**开始 PDF**。
  - **Android**：轻点 **Start Streaming**。

## vMix

1. 点击左下角的 **Add Input**，然后选择 **NDI**（在列表中，或根据版本不同在 **NDI / Desktop Capture** 标签页中）。
2. 选择您的手机：
   - iPhone 和 iPad：« 设备名称 (Screenshare) »
   - Android：« 设备名称 (Android Screen) »
3. 点击 **OK**。输入随即出现，带有画面和声音。

## Wirecast

1. 点击某个图层上的 **+** 添加镜头，然后选择 **NDI** 来源类型。
2. 在网络上的 NDI 来源列表中选择您的手机（名称同上）。
3. 该镜头会显示手机的画面。

## 其他 NDI 应用

任何能接收 NDI 的应用用法都相同：例如 **NDI Studio Monitor**（免费，包含在 NDI Tools 中）可在电脑上查看画面，或者 **TriCaster**。查找相同的来源名称即可。

:::tip[一个来源，适用一切]
无论您共享什么，NDI 来源都保持不变：在应用中从 **屏幕** 切换到 **PDF** 或 **摄像头**，vMix 或 Wirecast 仍使用同一个输入。
:::

## 小贴士

- 使用 5 GHz Wi-Fi，或让电脑使用有线网络，画面会更流畅。
- 在手机上打开 **勿扰模式**，避免通知出现在直播中。
- 列表中没有 NDI 来源？请参阅[故障排除](/zh-cn/ndi-screenshare/troubleshooting/)。
- Android 且没有 NDI：vMix 可以将网页显示为输入（**Web Browser**）。请使用 [Web Viewer](/zh-cn/ndi-screenshare/web-viewer/) 链接。
