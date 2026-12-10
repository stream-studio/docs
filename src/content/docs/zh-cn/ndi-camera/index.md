---
title: Stream Studio NDI Camera
description: 通过 NDI®、浏览器链接或 RTSP，把 iPhone 变成可用于 OBS、vMix、Zoom 等软件的直播摄像机。
sidebar:
  label: 概览
---

**Stream Studio NDI Camera** 可以把您的 iPhone 变成无线直播摄像机。电脑通过局域网接收画面，无需线缆，也无需采集卡。可用于 OBS Studio、vMix、Wirecast、TriCaster、Zoom、Teams、Meet、VLC，或直接在网页浏览器中观看。

:::note[截图]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
截图即将推出。
:::

## 三种接收画面的方式

应用会**同时**通过三种方式发送画面。请选择适合您软件的方式。

| | 浏览器链接（WebRTC） | NDI® | RTSP |
|---|---|---|---|
| **地址** | `http://IP:8080` | 按名称显示，例如 « Stream Studio Cam A1B » | `rtsp://IP:8554/preview` |
| **电脑上需要安装** | 无需安装 | vMix、Wirecast、TriCaster 已内置。OBS 需要 DistroAV 插件 + NDI Runtime。Zoom/Teams/Meet 需要 NDI Tools。 | 无需安装（VLC 或您的编码器） |
| **延迟** | 低 | 最低 | 较高（取决于播放器） |
| **Tally 指示灯** | 无 | 有（红色 / 绿色边框） | 无 |
| **所需网络带宽** | 几 Mbit/s | 每个接收端约 45 Mbit/s（720p）、100 Mbit/s（1080p）、400 Mbit/s（4K） | 几 Mbit/s |
| **最适合** | OBS、任意浏览器、快速搭建 | 多机位制作、vMix、TriCaster | VLC、硬件编码器、录像机 |

:::tip[不确定选哪个？先用浏览器链接]
它在任何地方都能用，无需安装，所需带宽也很少。之后随时可以改用 NDI。
:::

## 准备工作

- 一部安装了 **Stream Studio NDI Camera** 的 iPhone。
- 一台与 iPhone 处于**同一网络**的电脑（或平板、电视盒子）：
  - 同一个 Wi-Fi 网络（最好是 5 GHz），**或者**
  - 在 iPhone 上插入 **USB-C 以太网转换器**，并用网线连接路由器。这是最稳定的方式。
- 应用请求时，请允许 **相机**、**本地网络** 和 **麦克风（可选）** 权限。没有本地网络权限，电脑就无法找到 iPhone。

## 2 分钟快速上手

1. 打开应用。首次使用时，在 **您想在哪里看到 iPhone 的画面？** 中选择（OBS Studio；vMix, Wirecast, TriCaster；Zoom, Teams, Meet；或 VLC 或其他 RTSP 播放器），并允许相关权限。
2. 将 iPhone 和电脑连接到同一个 Wi-Fi 网络。
3. 轻点屏幕底部的大号 **直播** 按钮。顶部标记会显示 **LIVE** 和您的摄像机名称。
4. 随后会出现 **连接您的软件** 卡片，其中包含适用于您所选软件的具体步骤和链接。按照提示操作：
   - **OBS**：使用链接 `http://IP:8080` 添加浏览器来源。请参阅 [OBS Studio](/zh-cn/ndi-camera/obs/)。
   - **vMix、Wirecast、TriCaster**：添加 NDI 输入。请参阅 [vMix、Wirecast、TriCaster](/zh-cn/ndi-camera/vmix-wirecast-tricaster/)。
   - **Zoom、Teams、Meet**：使用 NDI Webcam。请参阅 [Zoom、Teams、Meet](/zh-cn/ndi-camera/zoom-teams-meet/)。
   - **VLC**：打开 RTSP 链接。请参阅 [RTSP 与 VLC](/zh-cn/ndi-camera/rtsp-vlc/)。
5. 软件一连接，标记就会显示 **已连接 1 个**。您已经开始直播了！

:::tip
轻点链接旁边的分享图标，即可把链接发送到电脑（隔空投送、信息、邮件……）。这比手动输入 IP 地址更快。
:::

## 随时找到链接

链接始终位于 **设置 → 浏览器页面**：

- **OBS / 浏览器预览**：`http://IP:8080`
- **远程控制**：`http://IP:8080/control`

`IP` 是 iPhone 在局域网中的地址，例如 `192.168.1.42`。应用会自动为您填写。

## 主屏幕一览

- **左上角**：状态。直播前显示 **就绪 · « 名称 »**；直播期间显示 **LIVE · 名称**、接收端数量和网络指示标签。
- **右上角**：**?** 按钮可打开本帮助。
- **底部栏**：麦克风静音、网格、手电筒 · **直播** 按钮 · 缩小、放大、切换摄像头。
- 其上方的**面板标签**：**相机**、**音频**、**曝光**、**缩放**、**对焦**、**风格**、**辅助**、**提词器** 和 **设置**。

## 后续步骤

- [相机设置](/zh-cn/ndi-camera/camera-settings/)：分辨率、帧率、曝光、对焦。
- [远程控制](/zh-cn/ndi-camera/remote-control/)：用平板或另一部手机控制 iPhone。
- [网络](/zh-cn/ndi-camera/network/)：获得流畅、不丢帧的画面。
- [故障排除](/zh-cn/ndi-camera/troubleshooting/)：找不到摄像机、黑屏、闪烁……
