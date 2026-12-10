---
title: 远程控制
description: 通过 /control 页面，用平板、另一部手机或电脑控制 iPhone 摄像机。
---

iPhone 一旦架上三脚架，就不必再去碰它。在同一网络中的任意设备上打开**远程控制页面**，即可在那里控制一切。

## 打开远程控制

1. 在 iPhone 上打开 Stream Studio NDI Camera（无需开始直播）。
2. 在**同一网络**中的平板、另一部手机或电脑上，打开 **设置 → 浏览器页面 → 远程控制** 中显示的链接，例如：

   ```
   http://192.168.1.42:8080/control
   ```

   直播期间，该链接也会显示在 **连接您的软件** 卡片中。

:::note[截图]
<!-- SCREENSHOT: the remote control page on a phone, with the preview, ON AIR badge, battery and the controls -->
截图即将推出。
:::

:::tip[添加到主屏幕]
在 iPad 或 iPhone 上，用 Safari 打开该页面，轻点 **分享 → 添加到主屏幕**。它会像应用一样全屏打开。
:::

## 可以做什么

远程控制页面以英文显示。下面列出的是页面上显示的英文标签。

### 直播与状态

- **Start live / Stop live**（开始 / 停止直播）。停止时会要求确认（**Stop the live?**），以免误操作。
- 摄像机名称旁的**标记**：**OFF**（未直播）、**LIVE**（直播中）、**ON AIR**（Tally 红色）、**PREVIEW**（Tally 绿色）或 **PAUSED**（摄像头被中断，例如来电）。
- **Battery**：电池电量，充电时显示 ⚡。
- **NDI**：NDI® 接收端数量。**Browsers**：浏览器观看者数量。
- **Quality**：当前分辨率（720p、1080p、4K）。
- **Temp.**：iPhone 的温度状态（**OK**、**Warm**（偏热）、**Hot**（过热）、**Critical**（严重））。

### 预览

摄像机的实时预览，边框颜色（红色或绿色）与 Tally 状态一致。预览随直播开始（**Live is off · the preview starts with the live**）。取消勾选底部的 **Show preview** 可以节省电量和带宽。

### 摄像头

- **⇄ Camera**：在前置和后置摄像头之间切换。
- **Torch**：打开或关闭手电筒（摄像头带闪光灯时）。
- **Mic**：将麦克风静音或取消静音（**Mic on** / **Mic off**）。
- **Lens**：选择镜头（广角、超广角、长焦……视 iPhone 机型而定）。
- **Zoom** 滑块。
- **Exposure** 滑块（自动模式下的亮度）和 **Exposure mode**：**Auto**（自动）、**Lock**（锁定）或 **Manual**（手动）。手动模式下，可设置 **ISO** 和 **Shutter**（快门速度）。
- **Focus**：**Auto**、**Lock**，或带滑块的 **Manual**。
- **White balance**：以开尔文为单位的色温滑块（2500 K 到 9000 K）和 **Auto** 按钮。

### 风格

- **Look** 预设：Natural、Vivid、Warm、Cool、Film、B&W、Noir。
- **LUT**：选择 iPhone 上已导入的 LUT，或选择 **None**（无）。
- **Skin smoothing**（磨皮）。

### 视频

- **Frame rate**：25、30、50 或 60 fps。
- **Stabilization**（防抖）：Off、Standard 或 Cinematic。
- **HDR**、**Mirror front**（前置镜像）和 **Center Stage**（人物居中）（iPhone 支持时显示）。

这些设置的详细说明请参阅[相机设置](/zh-cn/ndi-camera/camera-settings/)和[风格与 LUT](/zh-cn/ndi-camera/looks-and-luts/)。

## 建议

- 使用**平板或第二部手机**作为遥控器：可以放在电脑旁边，也可以在现场拿在手里。
- 该设备必须与 iPhone 处于**同一网络**。如果看到 **Camera unreachable · reconnecting…**，请检查 Wi-Fi，并确认 iPhone 上的应用已打开。
- 多人可以同时打开远程控制页面。任何更改都会同步显示给所有人。
- 在 iPhone 上所做的更改也会显示在远程控制页面上。
- 请让 iPhone 上的应用保持在前台。如果在未直播时应用进入后台，页面会断开连接，直到您再次打开应用。
