---
title: NDI ScreenShare
description: 通过 Wi-Fi 将手机的屏幕、摄像头、照片或 PDF 作为 NDI® 来源发送到 OBS、vMix 或 Wirecast。无需线缆，无需采集卡。
sidebar:
  label: 概览
---

**NDI ScreenShare**（在 iPhone 和 iPad 上名为 **ScreenShare**）可以把您的手机变成局域网中的 NDI® 来源。电脑通过 Wi-Fi 接收画面，无需线缆，也无需采集卡，可用于 OBS Studio、vMix、Wirecast 或任何能接收 NDI 的应用。

## 四种来源，一个应用

选择要发送的内容。无论您共享什么，制作软件看到的始终是**同一个 NDI 来源**。

| 来源 | 发送内容 | 声音 |
|---|---|---|
| **屏幕** | 屏幕上的一切：应用、游戏、演示文稿 | 应用的声音（在 iPhone 上打开麦克风后，还包括您的声音） |
| **摄像头** | 前置或后置摄像头，实时 1080p 画面 | 手机麦克风（可选） |
| **照片** | 图库中照片的幻灯片放映，1080p | 无 |
| **PDF** | 幻灯片逐页呈现，1080p | 无 |

各来源的详细说明：[四种来源](/zh-cn/ndi-screenshare/sources/)。

## iPhone/iPad 与 Android 的区别

| | iPhone 和 iPad | Android |
|---|---|---|
| **应用名称** | ScreenShare | NDI ScreenShare |
| **NDI 来源名称** | « 设备名称 (Screenshare) » | « 设备名称 (Android Screen) » |
| **开始共享屏幕** | 通过 iOS 的 **开始直播** 面板 | 轻点 **Start Streaming** 按钮，然后在 Android 的屏幕录制提示中确认 |
| **在后台共享屏幕** | 支持，可以离开应用 | 支持，通知会提示您正在直播 |
| **摄像头、照片、PDF** | 需保持应用打开 | 可在后台继续推流 |
| **Web Viewer（浏览器链接）** | 无 | 有，请参阅 [Web Viewer](/zh-cn/ndi-screenshare/web-viewer/) |

NDI 来源名称的第一部分是设备的网络名称，因此每部手机各不相同。括号中的部分始终不变。

## 准备工作

- 一部安装了本应用的手机或平板：iOS 17.5 或更高版本的 iPhone 或 iPad，或 Android 12 或更高版本的设备。
- 一台与手机处于**同一网络**的电脑（同一个 Wi-Fi，最好是 5 GHz；电脑也可以用网线连接到同一台路由器）。
- 电脑上的 NDI：
  - **OBS Studio**：免费的 **DistroAV** 插件和 **NDI Runtime**。请参阅 [OBS Studio](/zh-cn/ndi-screenshare/obs/)。
  - **vMix** 和 **Wirecast**：无需安装，它们原生支持接收 NDI。请参阅 [vMix 和 Wirecast](/zh-cn/ndi-screenshare/vmix-wirecast/)。
- 应用请求时，请允许 **本地网络** 权限（iPhone/iPad）。没有该权限，电脑就无法找到手机。

## 快速上手

### 在 iPhone 和 iPad 上

1. 打开 **ScreenShare**。首次使用时，介绍页面会请求 **本地网络** 权限：轻点 **允许本地网络**。
2. 将 iPhone 和电脑连接到同一个 Wi-Fi 网络。
3. 选择 **屏幕** 卡片，然后轻点 **开始**。iOS 直播面板随即打开：选择 **ScreenShare**，如需传送您的声音请打开麦克风，然后轻点 **开始直播**。
4. 在电脑上添加 NDI 来源，并选择 « 设备名称 (Screenshare) »。在 OBS 中：**来源 → + → NDI™ Source**。请参阅 [OBS Studio](/zh-cn/ndi-screenshare/obs/)。
5. 应用会显示 **直播中** 和 **NDI 接收端** 的数量。您已经开始直播了！

要停止，请在应用中轻点 **停止**，或轻点屏幕顶部的红色录制指示器。

### 在 Android 上

1. 打开 **NDI ScreenShare**，在底部栏中选择 **Screen**（屏幕）。
2. 将手机和电脑连接到同一个 Wi-Fi 网络。
3. 选择 **Portrait**（竖屏）或 **Landscape**（横屏），然后轻点 **Start Streaming**（开始推流）。
4. 首次使用时，应用会说明 **Sound of your apps**（应用的声音）：轻点 **Allow** 以发送应用的声音，或轻点 **Continue without sound**（不带声音继续）。然后接受 Android 的屏幕录制提示。
5. 在电脑上添加 NDI 来源，并选择 « 设备名称 (Android Screen) »。软件不支持 NDI？请改用 [Web Viewer](/zh-cn/ndi-screenshare/web-viewer/) 链接。
6. 应用会显示 **NDI receivers** 和 **Web viewers** 的数量。直播期间会一直显示一条通知，其中带有 **Stop** 按钮。

:::tip[打开勿扰模式]
共享屏幕时，弹出的通知也会被发送出去。开始直播前，请打开 **勿扰模式**。
:::

:::note[免费版]
应用免费，所有来源均可使用。免费版会在画面上添加水印；[ScreenShare Pro](/zh-cn/ndi-screenshare/pro/) 可以去除水印。
:::

## 后续步骤

- [OBS Studio](/zh-cn/ndi-screenshare/obs/)：安装 DistroAV 并添加 NDI 来源。
- [vMix 和 Wirecast](/zh-cn/ndi-screenshare/vmix-wirecast/)：添加 NDI 输入。
- [Web Viewer](/zh-cn/ndi-screenshare/web-viewer/)（Android）：在任意浏览器中观看，或在不使用 NDI 的情况下接入 OBS。
- [故障排除](/zh-cn/ndi-screenshare/troubleshooting/)：找不到来源、延迟、没有声音、水印。

---

NDI® 是 Vizrt NDI AB 的注册商标。
