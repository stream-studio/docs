---
title: OBS Studio
description: Zeige dein iPhone in OBS Studio mit einer Browser-Quelle (empfohlen, ohne Installation) oder mit NDI®.
---

Es gibt zwei Wege, dein iPhone in OBS Studio zu bringen. Wir empfehlen die **Browser-Quelle**: Du musst nichts installieren, und sie funktioniert in jedem Netzwerk. Wenn du die geringste Verzögerung oder ein Tally-Licht brauchst, nimm stattdessen [NDI®](#du-bevorzugst-ndi).

## Empfohlen: Browser-Quelle

### Bevor du startest

- iPhone und Computer sind im **selben WLAN** (oder das iPhone nutzt einen USB-C-Ethernet-Adapter).
- Stream Studio NDI Camera ist auf dem iPhone **geöffnet**.

### Schritte

1. Tippe auf dem iPhone auf **Live**. Die Karte **Software verbinden** zeigt deinen Link, zum Beispiel `http://192.168.1.42:8080`.
   Du findest ihn auch jederzeit unter **Einstellungen → Browser-Seiten → OBS-/Browser-Vorschau**.
2. Klicke in OBS unter **Quellen** auf **+** und wähle **Browser**. Gib ihr einen Namen (zum Beispiel „iPhone“) und klicke auf **OK**.
3. Füge bei **URL** den Link aus der App ein.
4. Stell **Breite** und **Höhe** passend zur Auflösung in der App ein:

   | Auflösung in der App | Breite | Höhe |
   |---|---|---|
   | 720p (Standard) | 1280 | 720 |
   | 1080p | 1920 | 1080 |
   | 4K | 3840 | 2160 |

   Die Karte in der App zeigt die genauen Werte für deine aktuelle Auflösung. Filmst du im **Hochformat**, tausch Breite und Höhe (zum Beispiel 720 × 1280).
5. Aktiviere **Audio über OBS steuern**, um den Ton des iPhone in OBS zu bekommen.
6. Klicke auf **OK**. Das Bild erscheint.

:::note[Screenshot]
<!-- SCREENSHOT: OBS Browser source properties with URL http://IP:8080, width 1280, height 720 and "Control audio via OBS" ticked -->
Screenshot folgt in Kürze.
:::

:::tip[Das Bild erscheint von selbst]
Du kannst die Browser-Quelle **vor** dem Start des Livestreams hinzufügen. OBS zeigt Schwarz, bis du auf **Live** tippst, dann erscheint das Bild automatisch. Beendest du den Livestream und startest ihn neu, kommt es von selbst zurück. Kein Aktualisieren nötig.
:::

In OBS zeigt die Seite **keinen Text** über deinem Bild (keine Meldung „Connecting…“): Du siehst beim Warten nur Schwarz, dann deine Kamera.

:::tip[Link an deinen Computer senden]
Tippe in der App neben dem Link auf das Kopieren-Symbol oder auf das Teilen-Symbol, um ihn per AirDrop, Nachrichten oder E-Mail zu senden.
:::

### Gut zu wissen

- Der Link bleibt gleich, solange dein iPhone dieselbe Adresse im Netzwerk behält. Ändert sich die Adresse (neues WLAN, Router-Neustart), aktualisiere die URL in den Eigenschaften der Quelle.
- Lass die App auf dem iPhone **geöffnet und im Vordergrund**.
- Fehlt der Ton, prüfe, ob **Audio über OBS steuern** aktiviert ist und die Quelle im **Audiomixer** nicht stummgeschaltet ist. Siehe [Audio](/de/ndi-camera/audio/).

## Du bevorzugst NDI®?

NDI ist ein professioneller Standard für Video über das Netzwerk. In OBS braucht es etwas mehr Einrichtung.

**Vorteile**

- Die **geringste Verzögerung**.
- Das **Tally-Licht**: ein roter Rahmen auf dem iPhone, wenn deine Kamera auf Sendung ist, ein grüner, wenn sie in der Vorschau ist. Praktisch bei mehreren Kameras.
- Ideal für Setups mit [mehreren Kameras](/de/ndi-camera/multicam/).

**Nachteile**

- Zwei kostenlose Installationen auf dem Computer: das Plugin **DistroAV** und die **NDI Runtime**.
- Ein **schnelles Netzwerk**: etwa 45 Mbit/s in 720p, 100 Mbit/s in 1080p und 400 Mbit/s in 4K. Nutze 5-GHz-WLAN oder, noch besser, ein Kabel. Siehe [Netzwerk](/de/ndi-camera/network/).

### Schritte

1. Installiere auf dem Computer das Plugin **DistroAV** für OBS und die **NDI Runtime** gemäß der [Installationsanleitung von DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation). Starte OBS neu.
   In der App hat der Bereich **Du bevorzugst NDI®?** der Hilfekarte die Taste **Installationslink für DistroAV an meinen Computer senden**.
2. Tippe auf dem iPhone auf **Live**.
3. Klicke in OBS unter **Quellen** auf **+** und wähle **NDI™ Source**.
4. Wähle bei **Source name** dein iPhone aus, zum Beispiel « Stream Studio Cam A1B ». Klicke auf **OK**.

:::note[Screenshot]
<!-- SCREENSHOT: OBS NDI Source properties with the iPhone selected in "Source name" -->
Screenshot folgt in Kürze.
:::

:::tip
Der Name in OBS ist der **Gerätename** aus den **Einstellungen**. Gib ihm einen klaren Namen wie „iPhone – Totale“, besonders wenn du mehrere iPhones nutzt.
:::

Erscheint das iPhone nicht in der Liste, siehe [Kamera nicht gefunden](/de/ndi-camera/troubleshooting/#kamera-wird-in-obs-vmix-oder-zoom-nicht-gefunden).
