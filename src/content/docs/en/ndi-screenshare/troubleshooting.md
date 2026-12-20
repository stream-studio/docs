---
title: Troubleshooting
description: NDI® source not visible in OBS or vMix, lag and picture quality, no sound, black picture, watermark still there after buying Pro.
---

## The NDI source doesn't appear

Your phone isn't in the NDI® source list of OBS, vMix or Wirecast. Check these points in order.

1. **Is sharing started?** The source only exists while the app is streaming: the app shows **LIVE** (iPhone/iPad) or the stream timer (Android).
2. **Same network?** The phone and the computer must be on the **same Wi-Fi network** and the same subnet. Not one on the main Wi-Fi and the other on a guest network, not the phone on mobile data. A computer wired to the **same router** is fine.
3. **Guest Wi-Fi, hotel, office or school network?** These networks often use **client isolation** (or "AP isolation"): devices can't see each other. Use another network, your own router, or turn isolation off in the router settings.
4. **Local network allowed? (iPhone and iPad)** Open iOS **Settings → Privacy & Security → Local Network** and turn on **ScreenShare**. Without it, the computer can't see the iPhone.
5. **Firewall on the computer?**
   - **Windows**: allow OBS, vMix or NDI Tools on **private networks** when Windows asks, and set your Wi-Fi or Ethernet connection as a **Private** network, not Public. Third-party antivirus firewalls can also block NDI.
   - **Mac**: in **System Settings → Network → Firewall**, allow incoming connections for OBS. In **System Settings → Privacy & Security → Local Network**, allow OBS.
6. **VPN?** Turn off any VPN on the computer and on the phone: it can hide the local network.
7. **OBS: is DistroAV installed with the NDI Runtime?** Without them, there is no **NDI™ Source** in OBS. See [OBS Studio](/en/ndi-screenshare/obs/).
8. **Restart**: stop and restart sharing in the app, and restart OBS or vMix.

### Discovery blocked on the network (mDNS / Bonjour)

NDI finds sources automatically with **mDNS** (Bonjour), a multicast protocol. Some routers, mesh systems or managed networks block multicast, so the source never shows up even though the network works.

- In the router settings, look for options such as **multicast**, **IGMP snooping** or **mDNS / Bonjour** and allow them.
- **Add the phone's IP address by hand.** Find the phone's IP address (Android: it's at the start of the Web Viewer link; iPhone: **Settings → Wi-Fi → ⓘ** next to your network). Then:
  - with **NDI Access Manager** (in the free NDI Tools), open **Remote Sources** and add the phone's IP address;
  - in OBS with DistroAV, add the IP address in the plugin's **extra IPs** setting (DistroAV settings in the **Tools** menu), then restart OBS.
- **Android, quick test**: open the [Web Viewer](/en/ndi-screenshare/web-viewer/) link on the computer. If the picture appears, the network is fine and the problem is NDI discovery or the firewall.

## Lag, stutter or poor quality

NDI sends high-quality video and needs a fast, stable network.

- Use **5 GHz Wi-Fi** (or Wi-Fi 6), close to the router. Avoid crowded 2.4 GHz networks.
- **Plug the computer into the router** with a cable: only the phone then uses Wi-Fi.
- Avoid other heavy traffic at the same time (downloads, cloud backups, video calls on the same Wi-Fi).
- Keep the phone **plugged in** and not too hot: a hot phone lowers its performance.
- **Photos** and **PDF** send a fixed picture in 1080p: they need far less bandwidth than the screen or the camera.
- On Android, the [Web Viewer](/en/ndi-screenshare/web-viewer/) is lighter than NDI on a weak network.
- In the computer software, scale the source to its real size: stretching a portrait phone screen to full screen makes it look blurry.

## No sound

**Screen on iPhone and iPad**

- The sound of your apps is sent automatically. For your **voice**, turn the **microphone** on in the iOS broadcast sheet (tap **Start**, then the microphone button) before **Start Broadcast**.
- Check the volume of the app you're sharing, and that silent mode isn't muting it.

**Screen on Android**

- Android needs the microphone permission to capture the sound of your apps. If you chose **Continue without sound**, allow the microphone for NDI ScreenShare in Android **Settings → Apps → NDI ScreenShare → Permissions**, then restart streaming.
- Some apps don't allow their sound to be captured: they stay silent in the stream.

**Camera**

- Check that **Sound on** is selected. If the app shows **Enable sound** or **No sound: the microphone is not allowed.**, tap it or allow the microphone in the phone settings.

**Photos and PDF** don't send any sound.

**In your software**

- OBS: check the source isn't muted in the **Audio Mixer**. With the Web Viewer, tick **Control audio via OBS** in the Browser source.
- vMix: check the input's audio is turned on.

## Black picture

- **Apps that protect their videos** (most streaming services) send a black picture: that's their copy protection, not a bug.
- **iPhone and iPad**: if ScreenShare was not selected in the iOS broadcast sheet, nothing is sent. Tap **Start**, choose **ScreenShare**, then **Start Broadcast**.
- **Android**: some apps hide their content from screen capture (banking apps, protected videos).

## Notifications appear in the stream

When you share the screen, everything on it is sent, including notifications. Turn on **Do Not Disturb** (or a Focus mode) before going live.

## The watermark is still there after buying Pro

1. Make sure you're signed in with the same **Apple Account** (iPhone/iPad) or **Google account** (Android) as for the purchase.
2. Restore your purchase:
   - **iPhone and iPad**: tap the gear icon (**Settings and help**), then **Restore purchases**. You should see **Your purchase has been restored.**
   - **Android**: open **Settings** in the bottom bar, then **Purchases → Restore purchases**. You should see **Your Pro purchase has been restored.**
3. Stop and restart sharing.

If the app says no purchase was found, check the account, and that your subscription is still active. See [ScreenShare Pro](/en/ndi-screenshare/pro/).
