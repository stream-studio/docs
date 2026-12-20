---
title: 四种来源
description: 在 iPhone、iPad 和 Android 上，将屏幕、带声音的摄像头画面、照片幻灯片或 PDF 幻灯片作为 NDI® 来源共享。
---

NDI ScreenShare **一次只发送一个来源**。请在开始前选好：直播期间来源选择器会被锁定（iPhone 上显示 **停止推流后才能更换信号源。**，Android 上显示 **Stop streaming to change the source.**）。

无论选择哪个来源，您的软件看到的都是**同一个 NDI 来源**：您可以从屏幕切换到 PDF，而无需改动 OBS 或 vMix 中的任何设置。

## 屏幕

屏幕上的一切：应用、游戏、演示文稿，以及应用的声音。

### 在 iPhone 和 iPad 上

1. 选择 **屏幕** 卡片，然后轻点 **开始**。
2. iOS 直播面板随即打开。选择 **ScreenShare**。
3. 如果还要传送您的声音，请在该面板中打开 **麦克风**。
4. 轻点 **开始直播**。短暂倒计时后，屏幕上的所有内容都会被发送出去。

现在您可以离开应用，打开想要展示的应用：屏幕会继续共享。要停止，请回到 ScreenShare 并轻点 **停止**，或轻点屏幕顶部的红色指示器并停止直播。

:::caution[部分应用显示黑屏]
保护视频内容的应用（大多数流媒体服务）会发送黑色画面：这是它们的版权保护，并非错误。
:::

### 在 Android 上

1. 在底部栏中选择 **Screen**（屏幕）。
2. 根据您握持手机的方向，选择 **Portrait**（竖屏）或 **Landscape**（横屏）。
3. 轻点 **Start Streaming**（开始推流）。
4. 首次使用时，**Sound of your apps**（应用的声音）页面会说明为什么 Android 需要麦克风权限才能采集应用的声音。不会录制任何内容：声音会直接发送到您的接收端。轻点 **Allow**，或轻点 **Continue without sound**（不带声音继续）只共享画面。
5. 接受 Android 的屏幕录制提示。

直播期间会一直显示一条通知（**Sharing your screen**）；轻点其中的 **Stop** 按钮即可结束推流。Android 也可能自行停止录制，例如通过状态栏指示器停止，或在您锁定手机时。

:::note
有些应用不允许 Android 采集其声音或画面。这种情况下，它们在推流中会保持静音或黑屏。
:::

## 摄像头

前置或后置摄像头，实时 1080p 画面，搭配手机麦克风。

1. 选择 **摄像头**（Android：**Camera**）。
2. 选择 **前置摄像头** 或 **后置摄像头**（Android：**Front camera** 或 **Back camera**）。在 Android 上，还需选择 **Portrait** 或 **Landscape**。
3. 选择 **声音开** 或 **声音关**（Android：**Sound on** 或 **Sound off**）。
4. 轻点 **启动摄像头**（iPhone/iPad）或 **Start Streaming**（Android）。推流开始后会显示预览。

首次使用时，应用会请求 **相机** 和 **麦克风** 权限。如果您拒绝了麦克风权限，仍然可以不带声音推流；应用会显示 **开启声音**，方便您稍后再允许。如果拒绝了相机权限，应用会显示 **此信号源需要访问摄像头。你可以在应用设置中允许访问。**，并提供一个打开设置的按钮。

:::tip[需要专业相机控制？]
如需手动对焦和曝光、白平衡、变焦和 4K，请使用我们的 [NDI Camera](/zh-cn/ndi-camera/) 应用。
:::

## 照片

用手机控制的幻灯片放映。

1. 选择 **照片**（Android：**Photos**），然后轻点 **选择照片**（Android：**Choose photos**），在图库或相册中选择照片。
2. 轻点 **开始照片**（iPhone/iPad）或 **Start Streaming**（Android）。
3. 使用 **上一个** 和 **下一步**（Android：**Previous** 和 **Next**）切换照片。计数器会显示当前位置，例如 **照片 2 / 8**。

每张照片都以 **1920 × 1080** 发送，居中显示在黑色背景上（竖拍照片两侧会出现黑边）。使用 **更换照片**（Android：**Change photos**）可以重新选择。

## PDF

像幻灯片一样演示 PDF：在手机上翻页，接收端以 1080p 显示当前页面。

1. 选择 **PDF**，然后轻点 **打开 PDF**（Android：**Open a PDF**）并选择文件（“文件”应用、Google 云端硬盘……）。
2. 轻点 **开始 PDF**（iPhone/iPad）或 **Start Streaming**（Android）。
3. 使用 **上一个** 和 **下一步**（Android：**Previous** 和 **Next**）翻页（**第 3 / 12 页**）。

每一页都以 **1920 × 1080** 发送，居中显示在画面中（iPhone 和 iPad 上为白边，Android 上为黑边）。从 PowerPoint、Keynote 或 Google 幻灯片以 **16:9** 比例导出 PDF，即可铺满整个画面。使用 **打开其他 PDF**（Android：**Open another PDF**）可以更换文件。

如果看到 **无法打开此 PDF（文件受保护或已损坏）。**，请移除密码保护，或重新导出 PDF。

## 须知

- **在 iPhone 和 iPad 上**，摄像头、照片和 PDF 由应用本身发送：请让 ScreenShare 保持**打开并处于前台**。只有 **屏幕** 来源在离开应用后仍能继续工作。
- **在 Android 上**，所有来源都可以在后台继续推流。通知会显示正在发送的内容（**Sharing your screen**、**Streaming your camera**、**Streaming photos / PDF**），并带有 **Stop** 按钮。
- 免费版会在所有来源上添加水印。请参阅 [ScreenShare Pro](/zh-cn/ndi-screenshare/pro/)。
