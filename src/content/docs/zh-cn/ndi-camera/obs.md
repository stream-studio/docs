---
title: OBS Studio
description: 通过浏览器来源（推荐，无需安装）或 NDI® 在 OBS Studio 中显示 iPhone 画面。
---

将 iPhone 画面接入 OBS Studio 有两种方式。我们推荐使用**浏览器来源**：无需安装任何东西，在任何网络下都能使用。如果您需要最低延迟或 Tally 指示灯，请改用 [NDI®](#更喜欢-ndi)。

## 推荐：浏览器来源

### 开始之前

- iPhone 和电脑连接在**同一个 Wi-Fi 网络**（或 iPhone 使用 USB-C 以太网转换器）。
- iPhone 上已**打开** Stream Studio NDI Camera。

### 步骤

1. 在 iPhone 上轻点 **直播** 按钮。**连接您的软件** 卡片会显示您的链接，例如 `http://192.168.1.42:8080`。
   您也可以随时在 **设置 → 浏览器页面 → OBS / 浏览器预览** 中找到它。
2. 在 OBS 的 **来源** 中点击 **+**，选择 **浏览器**。为其命名（例如“iPhone”），然后点击 **确定**。
3. 在 **URL** 中粘贴应用里的链接。
4. 将 **宽度** 和 **高度** 设置为与应用中所选分辨率一致：

   | 应用中的分辨率 | 宽度 | 高度 |
   |---|---|---|
   | 720p（默认） | 1280 | 720 |
   | 1080p | 1920 | 1080 |
   | 4K | 3840 | 2160 |

   应用的卡片会显示与当前分辨率对应的准确数值。如果您以**竖屏**拍摄，请对调宽度和高度（例如 720 × 1280）。
5. 勾选 **通过 OBS 控制音频**，即可在 OBS 中获取 iPhone 的声音。
6. 点击 **确定**。画面随即出现。

:::note[截图]
<!-- SCREENSHOT: OBS Browser source properties with URL http://IP:8080, width 1280, height 720 and "Control audio via OBS" ticked -->
截图即将推出。
:::

:::tip[画面会自动出现]
您可以在开始直播**之前**添加浏览器来源。在您轻点 **直播** 按钮之前，OBS 会显示黑屏，之后画面会自动出现。停止并重新开始直播时，画面也会自动恢复，无需刷新。
:::

在 OBS 中，页面**不会在画面上显示任何文字**（不会出现“Connecting…”等提示）：等待时只显示黑屏，然后就是您的摄像机画面。

:::tip[把链接发送到电脑]
在应用中链接的旁边，轻点复制图标，或轻点分享图标通过隔空投送、信息或邮件发送。
:::

### 须知

- 只要 iPhone 在网络中的地址不变，链接就保持不变。如果地址发生变化（更换 Wi-Fi、重启路由器），请在来源属性中更新 URL。
- 请让 iPhone 上的应用保持**打开并处于前台**。
- 如果没有声音，请确认已勾选 **通过 OBS 控制音频**，并且该来源在 **混音器** 中未被静音。请参阅[音频](/zh-cn/ndi-camera/audio/)。

## 更喜欢 NDI®？

NDI 是一种专业的网络视频传输标准。在 OBS 中使用它需要多一点设置。

**优点**

- **延迟最低**。
- **Tally 指示灯**：摄像机正在播出时 iPhone 显示红色边框，处于预览时显示绿色边框。多机位时非常方便。
- 非常适合[多机位](/zh-cn/ndi-camera/multicam/)。

**缺点**

- 需要在电脑上安装两个免费组件：**DistroAV** 插件和 **NDI Runtime**。
- 需要**高速网络**：720p 约 45 Mbit/s，1080p 约 100 Mbit/s，4K 约 400 Mbit/s。请使用 5 GHz Wi-Fi，最好使用网线。请参阅[网络](/zh-cn/ndi-camera/network/)。

### 步骤

1. 在电脑上按照 [DistroAV 安装指南](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) 安装 OBS 的 **DistroAV** 插件和 **NDI Runtime**，然后重启 OBS。
   在应用中，帮助卡片的 **更喜欢 NDI®？** 部分有一个 **将 DistroAV 安装链接发送到我的电脑** 按钮。
2. 在 iPhone 上轻点 **直播** 按钮。
3. 在 OBS 的 **来源** 中点击 **+**，选择 **NDI™ Source**。
4. 在 **Source name** 中选择您的 iPhone，例如 « Stream Studio Cam A1B »，然后点击 **确定**。

:::note[截图]
<!-- SCREENSHOT: OBS NDI Source properties with the iPhone selected in "Source name" -->
截图即将推出。
:::

:::tip
OBS 中显示的名称就是 **设置** 中的 **设备名称**。请设置一个清晰的名称，例如“iPhone – 全景”，尤其是在使用多台 iPhone 时。
:::

如果列表中没有出现 iPhone，请参阅[找不到摄像机](/zh-cn/ndi-camera/troubleshooting/#在-obsvmix-或-zoom-中找不到摄像机)。
