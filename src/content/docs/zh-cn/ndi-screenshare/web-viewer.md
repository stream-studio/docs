---
title: Web Viewer（Android）
description: 通过私密链接，在任意网页浏览器或 OBS 浏览器来源中观看 Android 手机的推流。无需 NDI®。
---

:::note[仅限 Android]
Web Viewer 仅在 **Android 版 NDI ScreenShare** 中提供。iPhone 和 iPad 上没有此功能：请改用 NDI®（[OBS Studio](/zh-cn/ndi-screenshare/obs/)、[vMix 和 Wirecast](/zh-cn/ndi-screenshare/vmix-wirecast/)）。
:::

**Web Viewer** 会在网页浏览器中显示您的推流，与 NDI 同时进行。无需安装任何东西：它可以在电脑、平板或另一部手机上的 Chrome、Edge、Safari 或 Firefox 中使用，也可以用于 **OBS 浏览器来源**。当 NDI 不可用时，或者想给现场的人展示推流画面时，它非常方便。

## 您的私密链接

应用中的 **Web Viewer** 卡片会显示您的链接，例如：

```text
http://192.168.1.42:8080/?k=Ab3dEf…
```

- `192.168.1.42` 是手机在 Wi-Fi 中的地址。
- `8080` 是 Web Viewer 的端口。
- `?k=…` 是您的**私密密钥**。**Private link: only people with this link can watch.**（私密链接：只有拥有此链接的人才能观看。）没有密钥时，浏览器只会显示 **Access key required**。

链接在推流期间有效。它在每次推流之间保持不变，因此您可以将其保存在 OBS 中或添加为书签。如果手机在网络中获得了新地址（更换 Wi-Fi、重启路由器），链接的开头部分会变化：请重新复制。

:::tip[保留密钥]
请始终使用 **Copy**（复制）按钮复制**完整**链接。不要删掉结尾的 `?k=…`。
:::

## 在浏览器中观看

1. 在手机上开始推流（**Start Streaming**）。
2. 在 **Web Viewer** 卡片中轻点 **Copy**，然后将链接发送到电脑（邮件、聊天应用……），或手动输入。
3. 在连接**同一个 Wi-Fi 网络**的设备上，用浏览器打开该链接。
4. 画面随即出现。如果浏览器显示 **▶ Click to Play**，请点击它（浏览器有时会在您点击之前阻止带声音的播放）。

卡片会显示已连接的观看者数量（**1 viewer connected**），预览下方会出现 **Web viewers** 计数器。最多可有 **4 位观看者** 同时观看。

## 在 OBS 中使用（无需 NDI）

1. 在 **来源** 中点击 **+**，选择 **浏览器**。
2. 在 **URL** 中粘贴完整链接。
3. 将 **宽度** 和 **高度** 设置为与推流一致：横屏以及照片和 PDF 为 **1920 × 1080**，竖屏的屏幕或摄像头为 **1080 × 1920**。
4. 勾选 **通过 OBS 控制音频**，即可在 OBS 中获取声音。
5. 点击 **确定**。

同一个链接也可以在 vMix 中作为 **Web Browser** 输入使用。

## 生成新链接

把链接给了别人，现在想取消其访问权限？请停止推流，然后在 Web Viewer 卡片中轻点 **New link**（新链接）。旧链接随即失效。（推流期间 **New link** 不可用。）别忘了更新 OBS 中的 URL。

## Web Viewer 还是 NDI？

| | Web Viewer | NDI® |
|---|---|---|
| **电脑上需要安装** | 无需安装 | OBS 需要 DistroAV + NDI Runtime；vMix、Wirecast 无需安装 |
| **可用于** | 任意浏览器、OBS 浏览器来源、vMix Web Browser | OBS（配合 DistroAV）、vMix、Wirecast、NDI Tools…… |
| **网络** | 较轻（压缩视频） | 需要更多带宽 |
| **延迟** | 低 | 最低 |
| **观看者** | 最多 4 位 | 多个 NDI 接收端 |

## 如果无法使用

- **Connect your phone to Wi-Fi to get the Web Viewer link.**：手机未连接 Wi-Fi。Web Viewer 只能在局域网中使用。
- **Access key required**：链接不完整。请从应用中重新复制完整链接。
- **Disconnected. Reconnecting...**：推流已停止，或手机断开了 Wi-Fi。请重新开始推流；页面会自动重新连接。
- 页面完全无法加载：请检查电脑是否连接在**同一个 Wi-Fi**，以及网络是否隔离了设备（访客 Wi-Fi）。请参阅[故障排除](/zh-cn/ndi-screenshare/troubleshooting/)。
