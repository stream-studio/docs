---
title: vMix, Wirecast, TriCaster
description: Füge dein iPhone als NDI®-Eingang in vMix, Wirecast oder TriCaster hinzu.
---

vMix, Wirecast und TriCaster unterstützen NDI® von Haus aus: Du musst **nichts installieren**. Dein iPhone erscheint als NDI-Quelle im Netzwerk.

## Bevor du startest

- iPhone und Computer sind im **selben Netzwerk**. NDI braucht eine schnelle Verbindung: 5-GHz-WLAN oder einen USB-C-Ethernet-Adapter. Siehe [Netzwerk](/de/ndi-camera/network/).
- Stream Studio NDI Camera ist auf dem iPhone geöffnet.

## Schritte

1. Tippe auf dem iPhone auf **Live**. Das Badge zeigt **LIVE** und deinen Kameranamen, zum Beispiel « Stream Studio Cam A1B ».
2. Füge in deiner Software einen NDI-Eingang hinzu:
   - **vMix**: **Add Input → NDI**, dann « Stream Studio Cam A1B » auswählen.
   - **Wirecast**: Füge einen neuen Shot hinzu und wähle dein iPhone aus den NDI-Quellen.
   - **TriCaster**: Wähle in der Konfiguration eines Eingangs dein iPhone aus den NDI-Quellen im Netzwerk.
3. Das Bild erscheint. Auf dem iPhone zeigt das Badge **1 verbunden**.

:::note[Screenshot]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
Screenshot folgt in Kürze.
:::

## Tally-Licht

Wenn deine Software Tally-Informationen sendet, zeigt das iPhone sie an:

- **Roter Rahmen** und **On Air** im Badge: Deine Kamera ist live auf dem Programmausgang.
- **Grüner Rahmen**: Deine Kamera ist in der Vorschau, bereit zum Einsatz.

So weiß die Person vor der Kamera, wann sie auf Sendung ist. Siehe [Mehrere Kameras](/de/ndi-camera/multicam/).

## Tipps

- Benenne die Kamera unter **Einstellungen → Gerätename** um (zum Beispiel „Cam 1 – Moderation“). Deine Software zeigt dann den neuen Namen.
- Friert das Bild ein oder ruckelt es, senke die Auflösung auf **720p** oder nutze ein Kabel. Die App zeigt ein rotes Banner **Netzwerk überlastet**, wenn das Netzwerk nicht mitkommt.
- Das Bild übernimmt die Ausrichtung des iPhone beim Start des Livestreams. Um immer im Querformat zu senden, stell **Einstellungen → Video → Ausrichtung → Immer Querformat** ein.

:::tip[Kein NDI? Nimm den Browser-Link]
vMix kann auch eine Webseite als Eingang anzeigen (**Web Browser**). Nutze den Link `http://IP:8080` aus der App, genau wie bei der [Browser-Quelle in OBS](/de/ndi-camera/obs/). Du verlierst das Tally-Licht, brauchst aber viel weniger Bandbreite.
:::

Erscheint dein iPhone nicht in der Liste, siehe [Kamera nicht gefunden](/de/ndi-camera/troubleshooting/#kamera-wird-in-obs-vmix-oder-zoom-nicht-gefunden).
