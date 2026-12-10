---
title: Stream Studio NDI Camera
description: Mach dein iPhone zur Live-Kamera für OBS, vMix, Zoom und mehr – über NDI®, einen Browser-Link oder RTSP.
sidebar:
  label: Übersicht
---

**Stream Studio NDI Camera** macht dein iPhone zur kabellosen Live-Kamera. Dein Computer empfängt das Bild über dein lokales Netzwerk, ohne Kabel und ohne Capture-Karte. Nutze es in OBS Studio, vMix, Wirecast, TriCaster, Zoom, Teams, Meet, VLC oder einfach in einem Webbrowser.

:::note[Screenshot]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
Screenshot folgt in Kürze.
:::

## Drei Wege, das Bild zu empfangen

Die App sendet das Bild auf drei Wegen **gleichzeitig**. Wähle den, der zu deiner Software passt.

| | Browser-Link (WebRTC) | NDI® | RTSP |
|---|---|---|---|
| **Adresse** | `http://IP:8080` | Wird mit Namen angezeigt, z. B. « Stream Studio Cam A1B » | `rtsp://IP:8554/preview` |
| **Installation auf dem Computer** | Nichts | In vMix, Wirecast, TriCaster integriert. OBS braucht das Plugin DistroAV + NDI Runtime. Zoom/Teams/Meet brauchen die NDI Tools. | Nichts (VLC oder dein Encoder) |
| **Verzögerung (Latenz)** | Gering | Am geringsten | Höher (hängt vom Player ab) |
| **Tally-Licht** | Nein | Ja (roter / grüner Rahmen) | Nein |
| **Benötigtes Netzwerk** | Ein paar Mbit/s | Etwa 45 Mbit/s (720p), 100 Mbit/s (1080p), 400 Mbit/s (4K) pro Empfänger | Ein paar Mbit/s |
| **Ideal für** | OBS, jeden Browser, schnelle Setups | Produktionen mit mehreren Kameras, vMix, TriCaster | VLC, Hardware-Encoder, Rekorder |

:::tip[Unsicher? Fang mit dem Browser-Link an]
Er funktioniert überall, ohne Installation, und braucht wenig Bandbreite. Zu NDI kannst du später wechseln.
:::

## Was du brauchst

- Ein iPhone mit installierter **Stream Studio NDI Camera**.
- Einen Computer (oder ein Tablet oder eine TV-Box) im **selben Netzwerk** wie das iPhone:
  - im selben WLAN (5 GHz ist am besten), **oder**
  - mit einem **USB-C-Ethernet-Adapter** am iPhone und einem Kabel zu deinem Router. Das ist die zuverlässigste Lösung.
- Wenn die App fragt, erlaube **Kamera**, **Lokales Netzwerk** und (optional) **Mikrofon**. Ohne die Berechtigung für das lokale Netzwerk kann dein Computer das iPhone nicht finden.

## Schnellstart in 2 Minuten

1. Öffne die App. Wähle beim ersten Mal, **wo du dein iPhone sehen möchtest** (OBS Studio; vMix, Wirecast, TriCaster; Zoom, Teams, Meet; oder VLC oder ein anderer RTSP-Player), und akzeptiere die Berechtigungen.
2. Verbinde iPhone und Computer mit demselben WLAN.
3. Tippe unten auf dem Bildschirm auf die große Taste **Live**. Das Badge oben zeigt **LIVE** und deinen Kameranamen.
4. Eine Karte **Software verbinden** erscheint mit den genauen Schritten und dem Link für die gewählte Software. Folge ihr:
   - **OBS**: Füge eine Browser-Quelle mit dem Link `http://IP:8080` hinzu. Siehe [OBS Studio](/de/ndi-camera/obs/).
   - **vMix, Wirecast, TriCaster**: Füge einen NDI-Eingang hinzu. Siehe [vMix, Wirecast, TriCaster](/de/ndi-camera/vmix-wirecast-tricaster/).
   - **Zoom, Teams, Meet**: Nutze NDI Webcam. Siehe [Zoom, Teams, Meet](/de/ndi-camera/zoom-teams-meet/).
   - **VLC**: Öffne den RTSP-Link. Siehe [RTSP und VLC](/de/ndi-camera/rtsp-vlc/).
5. Sobald sich deine Software verbindet, zeigt das Badge **1 verbunden**. Du bist live!

:::tip
Tippe auf das Teilen-Symbol neben einem Link, um ihn an deinen Computer zu senden (AirDrop, Nachrichten, E-Mail …). Das geht schneller, als eine IP-Adresse abzutippen.
:::

## Deine Links später wiederfinden

Die Links stehen immer unter **Einstellungen → Browser-Seiten**:

- **OBS-/Browser-Vorschau**: `http://IP:8080`
- **Fernsteuerung**: `http://IP:8080/control`

`IP` ist die Adresse deines iPhone im lokalen Netzwerk, zum Beispiel `192.168.1.42`. Die App setzt sie für dich ein.

## Der Hauptbildschirm auf einen Blick

- **Oben links**: Status. **Bereit · « Name »** vor dem Livestream; **LIVE · Name**, die Anzahl der Empfänger und die Netzwerkanzeige während des Livestreams.
- **Oben rechts**: Die Taste **?** öffnet diese Hilfe.
- **Untere Leiste**: Mikrofon stummschalten, Raster, Taschenlampe · Taste **Live** · Zoom −, Zoom +, Kamera wechseln.
- **Panel-Chips** darüber: **Kamera**, **Audio**, **Belichtung**, **Zoom**, **Fokus**, **Look**, **Hilfen**, **Teleprompter** und **Einstellungen**.

## Nächste Schritte

- [Kameraeinstellungen](/de/ndi-camera/camera-settings/): Auflösung, Bildrate, Belichtung, Fokus.
- [Fernsteuerung](/de/ndi-camera/remote-control/): Steuere das iPhone von einem Tablet oder einem anderen Telefon aus.
- [Netzwerk](/de/ndi-camera/network/): Für ein flüssiges Bild ohne ausfallende Frames.
- [Fehlerbehebung](/de/ndi-camera/troubleshooting/): Kamera nicht gefunden, schwarzes Bild, Flackern …
