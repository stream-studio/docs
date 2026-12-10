---
title: Audio
description: Choose the microphone, use AirPods or a wired mic, mute, and get the sound in OBS.
---

Stream Studio NDI Camera can send sound with the video. The microphone is **optional**: if you refused microphone access, you can still go live with video only.

## Choose the microphone

1. Tap the **Audio** chip.
2. Open the **Microphone** menu and choose:
   - **Automatic**: iOS picks the input (for example your AirPods as soon as they're connected). The name of the microphone in use is shown below.
   - **iPhone · front mic**, **iPhone · back mic** or **iPhone · bottom mic**: one of the iPhone's built-in microphones. Use the one facing the person who speaks.
   - **Wired headset**, a USB-C microphone or audio interface, or your **AirPods** by name.
3. Plugged in a new microphone? Tap **Refresh** to update the list.

If the microphone you chose is disconnected (AirPods back in their case…), the app goes back to **Automatic**.

The level meter on the right of the screen shows that sound is coming in.

:::note[Screenshot]
<!-- SCREENSHOT: the Audio panel with the Microphone menu open (Automatic, iPhone · front mic, AirPods…) -->
Screenshot coming soon.
:::

## AirPods and Bluetooth microphones

AirPods and other Bluetooth headsets work as wireless microphones, handy when the speaker is a few meters from the iPhone.

- Connect them to the iPhone as usual, then choose them in the **Microphone** menu (or leave **Automatic**).
- Bluetooth microphones have lower sound quality than the iPhone's built-in microphones or a wired mic, and add a little delay. For the best sound, use a wired USB-C or Lightning microphone.

## Mute

Tap the **microphone button** at the bottom left. When it's red and crossed out, the sound is muted. You can also mute from the [remote control](/en/ndi-camera/remote-control/) with the **Mic** button.

## Sound in OBS

- **Browser source**: tick **Control audio via OBS** in the source properties. The sound then appears in the OBS **Audio Mixer**. Without it, OBS doesn't capture the sound.
- **NDI® source**: the sound comes with the image automatically.

:::tip[Sound out of sync?]
If the sound is ahead of or behind the image, use **Advanced Audio Properties** in OBS (right-click the source in the Audio Mixer) and adjust **Sync Offset**.
:::

## Sound in other software

- **vMix, Wirecast, TriCaster**: the NDI input includes the sound.
- **Zoom, Teams, Meet**: see [Zoom, Teams, Meet](/en/ndi-camera/zoom-teams-meet/#sound).
- **Browser page**: if the browser blocks autoplay with sound, click **▶ Play**.

Still no sound? See [Troubleshooting](/en/ndi-camera/troubleshooting/#no-sound).
