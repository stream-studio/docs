---
title: 多机位
description: 同时使用多台 iPhone，设置唯一名称并使用 Tally 指示灯。
---

把多台 iPhone 组成多机位：全景、特写、俯拍……每台 iPhone 运行 Stream Studio NDI Camera，并作为独立的来源出现。

## 1. 为每台 iPhone 设置唯一名称

在每台 iPhone 上打开 **设置 → 设备名称**，设置一个清晰且不重复的名称，例如：

- `Cam 1 – Wide`
- `Cam 2 – Host`
- `Cam 3 – Table`

这个名称会显示在 OBS、vMix、Zoom 和 NDI® 工具中。新安装的应用已经带有唯一名称（« Stream Studio Cam » 加 3 个字符），但清晰的名称能在现场节省时间。

## 2. 选择连接方式

| | NDI | 浏览器链接 |
|---|---|---|
| **查找摄像机** | 在软件的 NDI 列表中按名称查找 | 每台 iPhone 一个链接（每台都有自己的 IP 地址） |
| **Tally 指示灯** | 有 | 无 |
| **网络** | 占用大：每台摄像机在 720p / 1080p / 4K 下约需 45 / 100 / 400 Mbit/s | 占用小：每台摄像机几 Mbit/s |
| **最适合** | vMix、TriCaster、搭配 DistroAV 的 OBS，使用有线或信号强的 5 GHz 网络 | 普通 Wi-Fi 下的 OBS |

:::caution[请计算总带宽]
使用 NDI 时，三台 1080p 的 iPhone 在同一网络中约需 300 Mbit/s。请使用 720p、5 GHz Wi-Fi，或 [USB-C 以太网转换器](/zh-cn/ndi-camera/network/#最稳定的方式usb-c-以太网转换器)。
:::

## 3. 使用 Tally 指示灯

使用 NDI 且软件发送 Tally 信号时：

- iPhone 上出现**红色边框**（标记中显示 **正在播出**）表示这台摄像机**正在节目输出中播出**；
- **绿色边框**表示它处于**预览**状态，随时可以切换。

镜头前的人就知道该看哪台 iPhone。[远程控制页面](/zh-cn/ndi-camera/remote-control/)也会显示相同的状态（**ON AIR** / **PREVIEW**）。

## 建议

- 在每台 iPhone 上设置**相同的帧率**（50 Hz 地区用 25/50 fps，60 Hz 地区用 30/60 fps）。
- 统一色彩：固定白平衡、锁定曝光并使用相同的风格。请参阅[风格与 LUT](/zh-cn/ndi-camera/looks-and-luts/#匹配多台摄像机)。
- 在电脑或平板上为每台 iPhone 打开一个[远程控制](/zh-cn/ndi-camera/remote-control/)标签页，就能在一处调整所有摄像机。
- 长时间拍摄时，请为每台 iPhone 接通电源。
