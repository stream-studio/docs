---
title: 音频
description: 选择麦克风、使用 AirPods 或有线麦克风、静音，以及在 OBS 中获取声音。
---

Stream Studio NDI Camera 可以随视频一起发送声音。麦克风是**可选的**：即使您拒绝了麦克风权限，也可以只发送视频进行直播。

## 选择麦克风

1. 轻点 **音频** 标签。
2. 打开 **Microphone** 菜单并选择：
   - **自动**：由 iOS 选择输入（例如 AirPods 一连接就会切换到 AirPods）。正在使用的麦克风名称会显示在下方。
   - **iPhone · 前置麦克风**、**iPhone · 后置麦克风** 或 **iPhone · 底部麦克风**：iPhone 的内置麦克风之一。请选择朝向说话人的那一个。
   - **有线耳机**、USB-C 麦克风或音频接口，或按名称显示的 **AirPods**。
3. 接入了新的麦克风？轻点 **Refresh** 刷新列表。

如果所选的麦克风断开连接（例如 AirPods 放回了充电盒），应用会切换回 **自动**。

屏幕右侧的电平表会显示是否有声音输入。

:::note[截图]
<!-- SCREENSHOT: the Audio panel with the Microphone menu open (Automatic, iPhone · front mic, AirPods…) -->
截图即将推出。
:::

## AirPods 和蓝牙麦克风

AirPods 和其他蓝牙耳机可以用作无线麦克风，适合说话人距离 iPhone 几米远的情况。

- 像平常一样将其连接到 iPhone，然后在 **Microphone** 菜单中选择（或保持 **自动**）。
- 蓝牙麦克风的音质不如 iPhone 内置麦克风或有线麦克风，并且会带来少许延迟。想要最佳音质，请使用 USB-C 或 Lightning 有线麦克风。

## 静音

轻点左下角的**麦克风按钮**。按钮变红并带斜线时表示已静音。也可以在[远程控制](/zh-cn/ndi-camera/remote-control/)页面用 **Mic** 按钮静音。

## 在 OBS 中获取声音

- **浏览器来源**：在来源属性中勾选 **通过 OBS 控制音频**。声音随后会出现在 OBS 的 **混音器** 中。不勾选的话，OBS 不会采集声音。
- **NDI® 来源**：声音会自动随画面一起传输。

:::tip[音画不同步？]
如果声音比画面快或慢，请在 OBS 中打开 **高级音频属性**（在混音器中右键点击该来源），调整 **同步偏移**。
:::

## 在其他软件中获取声音

- **vMix、Wirecast、TriCaster**：NDI 输入已包含声音。
- **Zoom、Teams、Meet**：请参阅 [Zoom、Teams、Meet](/zh-cn/ndi-camera/zoom-teams-meet/#声音)。
- **浏览器页面**：如果浏览器阻止了带声音的自动播放，请点击 **▶ Play**。

仍然没有声音？请参阅[故障排除](/zh-cn/ndi-camera/troubleshooting/#没有声音)。
