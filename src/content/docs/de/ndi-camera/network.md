---
title: Netzwerk
description: Die Netzwerkanzeige, wie viel Bandbreite jeder Modus braucht, WLAN-Tipps und die Nutzung eines USB-C-Ethernet-Adapters.
---

Dein Bild läuft über dein lokales Netzwerk. Ein gutes Netzwerk bedeutet ein flüssiges Bild; ein überlastetes bedeutet ausfallende Frames und Standbilder.

## Die Netzwerkanzeige

Während des Livestreams erscheint neben dem Badge **LIVE** eine **Netzwerkanzeige**. Sie zeigt:

- **wie der Stream das iPhone verlässt**: **Wi-Fi**, **USB-C-Kabel** oder **Persönlicher Hotspot**;
- die aktuelle **Upload-Geschwindigkeit**, zum Beispiel **Wi-Fi · 42 Mbit/s**.

Ihre Farbe zeigt dir, wie gut das Netzwerk mit NDI® mithält:

| Farbe | Bedeutung |
|---|---|
| Grau | Noch kein NDI-Empfänger: Es gibt nichts zu messen. |
| Grün | **Die Verbindung hält mit dem Stream mit.** |
| Orange | **Die Verbindung ist knapp: Einzelne Bilder können ausfallen.** |
| Rot | **Die Verbindung ist überlastet: Bilder fallen aus. Senken Sie die Auflösung oder nutzen Sie ein Kabel.** |

Ist das Netzwerk überlastet, erscheint ein rotes Banner: **Netzwerk überlastet: Bilder fallen aus. Auf 720p wechseln**. Tippe darauf, um mit einem Tipp auf 720p umzuschalten.

:::note
Die Anzeige misst den NDI-Stream. Browser und RTSP brauchen viel weniger Bandbreite und überlasten das Netzwerk selten.
:::

## Netzwerkdetails

Tippe auf die Anzeige, um das Fenster **Netzwerk** zu öffnen:

- **Der Stream läuft über**: Wi-Fi, USB-C-Kabel oder Persönlicher Hotspot.
- **Gesendet**: was das iPhone tatsächlich sendet.
- **Für NDI® benötigt**: was NDI senden sollte. Liegt **Gesendet** weit unter **Für NDI® benötigt**, kommt das Netzwerk nicht mit.
- **Browser-Zuschauer (WebRTC)**: Anzahl der **Zuschauer**, **Latenz**, **Paketverlust** und **Jitter** für alle, die in einem Browser oder einer OBS-Browser-Quelle zuschauen.
- **Auflösung**: direkt hier änderbar, auch während des Livestreams.
- **Tipps** für eine bessere Verbindung.

:::note[Screenshot]
<!-- SCREENSHOT: the Network sheet with "The stream goes through: Wi-Fi", Sent, Needed by NDI and the Resolution picker -->
Screenshot folgt in Kürze.
:::

## Wie viel Bandbreite?

| Auflösung | NDI® (pro Empfänger) | Browser / RTSP |
|---|---|---|
| 720p | etwa **45 Mbit/s** | ein paar Mbit/s |
| 1080p | etwa **100 Mbit/s** | ein paar Mbit/s |
| 4K | etwa **400 Mbit/s** | ein paar Mbit/s |

NDI sendet ein leicht komprimiertes Bild in sehr hoher Qualität: Deshalb ist es schnell und scharf, aber datenhungrig. **Jeder NDI-Empfänger** bekommt seine eigene Kopie: Zwei Computer, die das iPhone per NDI empfangen, brauchen die doppelte Bandbreite.

Der Browser-Link und RTSP senden komprimiertes H.264-Video, das nur ein paar Mbit/s braucht.

## WLAN-Tipps

- Nutze **5-GHz-WLAN** (oder Wi-Fi 6/6E) statt 2,4 GHz. Bei vielen Routern hat das 5-GHz-Netz „5G“ oder „5GHz“ im Namen.
- Bleib **nah am Router**, ohne Wände dazwischen.
- Verbinde den **Computer per Kabel mit dem Router**: Dann ist nur das iPhone im WLAN.
- Meide ausgelastete Netzwerke (andere Personen streamen oder laden herunter).
- Wenn das Bild einfriert, senke die Auflösung auf **720p**.

## Die zuverlässigste Lösung: ein USB-C-Ethernet-Adapter

Bei iPhones mit USB-C-Anschluss steckst du einen **USB-C-Ethernet-Adapter** ein und verbindest ihn per Kabel mit deinem Router oder Switch. Der Stream läuft dann über das Kabel: keine WLAN-Aussetzer, genug Bandbreite für 1080p und 4K über NDI.

:::tip
Wähle einen Adapter mit Stromdurchleitung (ein USB-C-Anschluss zum Laden), damit du das iPhone bei langen Livestreams laden kannst.
:::

### So erkennst du, dass NDI über das Kabel läuft

Starte den Livestream und schau auf die Netzwerkanzeige: Sie zeigt **USB-C-Kabel**. Im Fenster **Netzwerk** zeigt **Der Stream läuft über** ebenfalls **USB-C-Kabel**.

Steht dort noch **Wi-Fi**, schalte das WLAN auf dem iPhone aus (Kontrollzentrum), damit alles über das Kabel läuft. Die in der App angezeigten Links (`http://IP:8080`, RTSP) verwenden dann die Adresse des Kabels.

## Persönlicher Hotspot

Gibt es kein WLAN, kannst du auf dem iPhone den **Persönlichen Hotspot** einschalten und den Computer damit verbinden. Die Anzeige zeigt dann **Persönlicher Hotspot**. Für den Browser-Link oder RTSP reicht das; NDI in 1080p oder 4K kann zu viel sein.
