---
title: vMix、Wirecast、TriCaster
description: 在 vMix、Wirecast 或 TriCaster 中将 iPhone 添加为 NDI® 输入。
---

vMix、Wirecast 和 TriCaster 原生支持 NDI®：**无需安装任何东西**。您的 iPhone 会作为 NDI 来源出现在网络中。

## 开始之前

- iPhone 和电脑处于**同一网络**。NDI 需要高速连接：5 GHz Wi-Fi 或 USB-C 以太网转换器。请参阅[网络](/zh-cn/ndi-camera/network/)。
- iPhone 上已打开 Stream Studio NDI Camera。

## 步骤

1. 在 iPhone 上轻点 **直播** 按钮。标记会显示 **LIVE** 和您的摄像机名称，例如 « Stream Studio Cam A1B »。
2. 在您的软件中添加 NDI 输入：
   - **vMix**：**Add Input → NDI**，然后选择 « Stream Studio Cam A1B »。
   - **Wirecast**：添加一个新镜头，并从 NDI 来源中选择您的 iPhone。
   - **TriCaster**：在某个输入的配置中，从网络上的 NDI 来源里选择您的 iPhone。
3. 画面随即出现。iPhone 上的标记会显示 **已连接 1 个**。

:::note[截图]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
截图即将推出。
:::

## Tally 指示灯

当您的软件发送 Tally 信息时，iPhone 会显示出来：

- **红色边框**，标记中显示 **正在播出**：您的摄像机正在节目输出中播出。
- **绿色边框**：您的摄像机处于预览状态，随时可以切换。

这能帮助镜头前的人知道自己何时在播出。请参阅[多机位](/zh-cn/ndi-camera/multicam/)。

## 建议

- 在 **设置 → 设备名称** 中重命名摄像机（例如“Cam 1 – Host”）。软件中会显示新名称。
- 如果画面卡住或不流畅，请将分辨率降到 **720p** 或使用网线。网络跟不上时，应用会显示红色的 **网络饱和** 横幅。
- 画面方向跟随开始直播时 iPhone 的方向。如需始终发送横屏画面，请设置 **设置 → 方向 → 始终横屏**。

:::tip[没有 NDI？使用浏览器链接]
vMix 也可以将网页作为输入显示（**Web Browser**）。像 [OBS 浏览器来源](/zh-cn/ndi-camera/obs/) 一样，使用应用中的链接 `http://IP:8080` 即可。这样会失去 Tally 指示灯，但所需带宽少得多。
:::

如果列表中没有出现您的 iPhone，请参阅[找不到摄像机](/zh-cn/ndi-camera/troubleshooting/#在-obsvmix-或-zoom-中找不到摄像机)。
