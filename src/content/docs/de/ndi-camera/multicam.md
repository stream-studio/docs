---
title: Mehrere Kameras
description: Nutze mehrere iPhones gleichzeitig, mit eindeutigen Namen und Tally-Licht.
---

Nutze mehrere iPhones als Multikamera-Setup: eine Totale, eine Nahaufnahme, eine Ansicht von oben … Auf jedem iPhone läuft Stream Studio NDI Camera, und jedes erscheint als eigene Quelle.

## 1. Gib jedem iPhone einen eindeutigen Namen

Öffne auf jedem iPhone **Einstellungen → Gerätename** und vergib einen klaren, unterschiedlichen Namen, zum Beispiel:

- `Cam 1 – Totale`
- `Cam 2 – Moderation`
- `Cam 3 – Tisch`

Dieser Name wird in OBS, vMix, Zoom und den NDI®-Tools angezeigt. Neue Installationen bekommen schon einen eindeutigen Namen (« Stream Studio Cam » gefolgt von 3 Zeichen), aber ein klarer Name spart am Set Zeit.

## 2. Wähle die Verbindungsart

| | NDI | Browser-Link |
|---|---|---|
| **Kameras finden** | Über den Namen, in der NDI-Liste deiner Software | Ein Link pro iPhone (jedes hat seine eigene IP-Adresse) |
| **Tally-Licht** | Ja | Nein |
| **Netzwerk** | Hoch: etwa 45 / 100 / 400 Mbit/s pro Kamera in 720p / 1080p / 4K | Gering: ein paar Mbit/s pro Kamera |
| **Ideal für** | vMix, TriCaster, OBS mit DistroAV, in einem Kabelnetz oder starken 5-GHz-WLAN | OBS in einem normalen WLAN |

:::caution[Bandbreite zusammenrechnen]
Mit NDI brauchen drei iPhones in 1080p etwa 300 Mbit/s im selben Netzwerk. Nutze 720p, 5-GHz-WLAN oder [USB-C-Ethernet-Adapter](/de/ndi-camera/network/#die-zuverlässigste-lösung-ein-usb-c-ethernet-adapter).
:::

## 3. Nutze das Tally-Licht

Mit NDI gilt, wenn deine Software Tally sendet:

- Ein **roter Rahmen** auf dem iPhone (und **On Air** im Badge) bedeutet, dass diese Kamera **live auf dem Programmausgang** ist;
- ein **grüner Rahmen** bedeutet, dass sie in der **Vorschau** ist, bereit zum Umschalten.

Die Person vor der Kamera weiß so, in welches iPhone sie schauen soll. Die [Fernsteuerungsseite](/de/ndi-camera/remote-control/) zeigt denselben Zustand (**ON AIR** / **PREVIEW**).

## Tipps

- Stell auf jedem iPhone **dieselbe Bildrate** ein (25/50 fps in Ländern mit 50 Hz, 30/60 fps in Ländern mit 60 Hz).
- Gleiche die Farben an: fester Weißabgleich, gesperrte Belichtung und derselbe Look. Siehe [Looks und LUTs](/de/ndi-camera/looks-and-luts/#mehrere-kameras-angleichen).
- Öffne auf einem Computer oder Tablet für jedes iPhone einen eigenen Tab mit der [Fernsteuerung](/de/ndi-camera/remote-control/), um alle Kameras von einem Ort aus einzustellen.
- Schließ bei langen Sessions jedes iPhone ans Stromnetz an.
