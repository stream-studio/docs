---
title: RTSP und VLC
description: Sieh dir dein iPhone mit VLC, ffplay oder einem Hardware-Encoder über den RTSP-Link an oder nimm es auf.
---

RTSP ist ein Standard-Videolink, den viele Player, Encoder und Rekorder verstehen. Stream Studio NDI Camera bietet ihn zusätzlich zu NDI® und dem Browser-Link an, **ohne Installation**.

## Dein RTSP-Link

```
rtsp://IP:8554/preview
```

`IP` ist die Adresse deines iPhone, zum Beispiel `rtsp://192.168.1.42:8554/preview`. Wenn der Livestream läuft und noch kein Empfänger verbunden ist, zeigt die Karte **Software verbinden** den vollständigen Link (hast du beim ersten Öffnen der App „VLC oder ein anderer RTSP-Player“ gewählt, wird er groß angezeigt und du kannst ihn zum Kopieren auswählen).

:::note
Der RTSP-Link funktioniert **nur, während der Livestream läuft**. Tippe zuerst auf **Live**.
:::

## In VLC öffnen

1. Tippe auf dem iPhone auf **Live**.
2. Wähle in VLC **Medien → Netzwerkstream öffnen** (auf dem Mac: **File → Open Network**).
3. Füge den RTSP-Link ein und klicke auf **Wiedergabe**.

:::note[Screenshot]
<!-- SCREENSHOT: VLC "Open Network Stream" dialog with rtsp://IP:8554/preview -->
Screenshot folgt in Kürze.
:::

## Mit ffplay öffnen

Wenn du FFmpeg installiert hast:

```sh
ffplay rtsp://192.168.1.42:8554/preview
```

Für eine geringere Verzögerung kannst du die Pufferung reduzieren:

```sh
ffplay -fflags nobuffer -flags low_delay rtsp://192.168.1.42:8554/preview
```

## Encoder, Rekorder und andere Software

Die meisten Hardware-Encoder, Rekorder, Videowände und NVR-/Überwachungsprogramme akzeptieren eine RTSP-URL als Quelle. Füge denselben Link in ihren Eingang „RTSP“, „IP-Kamera“ oder „Netzwerkstream“ ein.

## Tipps

- RTSP braucht wenig Bandbreite (komprimiertes H.264-Video, ein paar Mbit/s) und funktioniert daher gut in einem normalen WLAN.
- Player puffern RTSP, daher ist die Verzögerung höher als bei NDI oder dem Browser-Link. Nutze NDI oder den Browser, wenn du eine geringe Latenz brauchst.
- Zeigt der Player direkt nach dem Start des Livestreams einen Fehler, warte ein paar Sekunden und versuch es noch einmal. Siehe [RTSP startet nicht](/de/ndi-camera/troubleshooting/#rtsp-fehler-503-oder-langsamer-start).
- Die Auflösung richtet sich nach der Einstellung in der App (standardmäßig 720p). Siehe [Kameraeinstellungen](/de/ndi-camera/camera-settings/#auflösung).
