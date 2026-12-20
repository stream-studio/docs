---
title: The four sources
description: Share your screen, your camera with sound, a photo slideshow or PDF slides as an NDI® source, on iPhone, iPad and Android.
---

NDI ScreenShare sends **one source at a time**. Choose it before you start: while you're live, the source selector is locked (**Stop the broadcast to change source.** on iPhone, **Stop streaming to change the source.** on Android).

Whatever the source, your software sees the **same NDI source**: you can switch from the screen to a PDF without touching OBS or vMix.

## Screen

Everything on your screen: apps, games, presentations, with the sound of your apps.

### On iPhone and iPad

1. Choose the **Screen** tile and tap **Start**.
2. The iOS broadcast sheet opens. Choose **ScreenShare**.
3. To send your voice too, turn the **microphone** on in this sheet.
4. Tap **Start Broadcast**. After a short countdown, everything on your screen is sent.

You can now leave the app and open the app you want to show: the screen keeps being shared. To stop, come back to ScreenShare and tap **Stop**, or tap the red indicator at the top of the screen and stop the broadcast.

:::caution[Black picture in some apps]
Apps that protect their videos (most streaming services) send a black picture: that's their copy protection, not a bug.
:::

### On Android

1. In the bottom bar, choose **Screen**.
2. Choose **Portrait** or **Landscape**, to match how you'll hold the phone.
3. Tap **Start Streaming**.
4. The first time, the **Sound of your apps** screen explains why Android needs the microphone permission to capture the sound of your apps. Nothing is recorded: the sound goes straight to your receiver. Tap **Allow**, or **Continue without sound** to share the picture only.
5. Accept Android's screen capture prompt.

A notification (**Sharing your screen**) stays visible while you're live; its **Stop** button ends the stream. Android can also stop the capture itself, for example from the status bar indicator or when you lock the phone.

:::note
Some apps don't let Android capture their sound or picture. In that case they stay silent or black in the stream.
:::

## Camera

The front or back camera, live in 1080p, with the phone microphone.

1. Choose **Camera**.
2. Choose **Front camera** or **Back camera**. On Android, also choose **Portrait** or **Landscape**.
3. Choose **Sound on** or **Sound off**.
4. Tap **Start Camera** (iPhone/iPad) or **Start Streaming** (Android). The preview appears when the broadcast starts.

The first time, the app asks for **camera** and **microphone** access. If you refuse the microphone, you can still stream without sound; the app shows **Enable sound** so you can allow it later. If camera access was refused, the app shows **Camera access is needed for this source. You can allow it in the app settings.** with a button to open the settings.

:::tip[Need pro camera controls?]
For manual focus and exposure, white balance, zoom and 4K, use our [NDI Camera](/en/ndi-camera/) app.
:::

## Photos

A slideshow you control from your phone.

1. Choose **Photos**, then **Choose photos** and select them in your library or gallery.
2. Tap **Start Photos** (iPhone/iPad) or **Start Streaming** (Android).
3. Use **Previous** and **Next** to change the photo. The counter shows where you are, for example **Photo 2 / 8**.

Each photo is sent in **1920 × 1080**, centred on a black background (portrait photos get black bars on the sides). Use **Change photos** to pick another selection.

## PDF

Present a PDF like slides: turn the pages from your phone, the receiver shows the current page in 1080p.

1. Choose **PDF**, then **Open a PDF** and pick your file (Files app, Google Drive…).
2. Tap **Start PDF** (iPhone/iPad) or **Start Streaming** (Android).
3. Use **Previous** and **Next** to turn the pages (**Page 3 / 12**).

Each page is sent in **1920 × 1080**, centred in the frame (white bars on iPhone and iPad, black bars on Android). Export your slides as PDF from PowerPoint, Keynote or Google Slides in **16:9** to fill the whole frame. Use **Open another PDF** to change file.

If you see **This PDF could not be opened (protected or damaged file).**, remove the password protection or export the PDF again.

## Good to know

- **On iPhone and iPad**, Camera, Photos and PDF are sent by the app itself: keep ScreenShare **open and in the foreground**. Only the **Screen** source keeps working when you leave the app.
- **On Android**, every source keeps streaming in the background. The notification shows what is being sent (**Sharing your screen**, **Streaming your camera**, **Streaming photos / PDF**) and has a **Stop** button.
- The free version adds a watermark to every source. See [ScreenShare Pro](/en/ndi-screenshare/pro/).
