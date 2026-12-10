---
title: Audio
description: Mikrofon wählen, AirPods oder ein Kabelmikrofon nutzen, stummschalten und den Ton in OBS bekommen.
---

Stream Studio NDI Camera kann den Ton zusammen mit dem Video senden. Das Mikrofon ist **optional**: Wenn du den Mikrofonzugriff abgelehnt hast, kannst du trotzdem nur mit Video live gehen.

## Mikrofon wählen

1. Tippe auf den Chip **Audio**.
2. Öffne das Menü **Microphone** und wähle:
   - **Automatisch**: iOS wählt den Eingang (zum Beispiel deine AirPods, sobald sie verbunden sind). Der Name des verwendeten Mikrofons steht darunter.
   - **iPhone · Mikro vorne**, **iPhone · Mikro hinten** oder **iPhone · Mikro unten**: eines der eingebauten Mikrofone des iPhone. Nimm das, das zur sprechenden Person zeigt.
   - **Kabel-Headset**, ein USB-C-Mikrofon oder Audio-Interface oder deine **AirPods** mit ihrem Namen.
3. Neues Mikrofon angeschlossen? Tippe auf **Refresh**, um die Liste zu aktualisieren.

Wird das gewählte Mikrofon getrennt (AirPods zurück im Case …), wechselt die App wieder zu **Automatisch**.

Die Pegelanzeige rechts auf dem Bildschirm zeigt dir, dass Ton ankommt.

:::note[Screenshot]
<!-- SCREENSHOT: the Audio panel with the Microphone menu open (Automatic, iPhone · front mic, AirPods…) -->
Screenshot folgt in Kürze.
:::

## AirPods und Bluetooth-Mikrofone

AirPods und andere Bluetooth-Headsets funktionieren als kabellose Mikrofone – praktisch, wenn die sprechende Person ein paar Meter vom iPhone entfernt ist.

- Verbinde sie wie gewohnt mit dem iPhone und wähle sie dann im Menü **Microphone** aus (oder lass **Automatisch** eingestellt).
- Bluetooth-Mikrofone klingen schlechter als die eingebauten Mikrofone des iPhone oder ein Kabelmikrofon und verursachen eine kleine Verzögerung. Für den besten Ton nimm ein USB-C- oder Lightning-Kabelmikrofon.

## Stummschalten

Tippe unten links auf die **Mikrofontaste**. Ist sie rot und durchgestrichen, ist der Ton stummgeschaltet. Du kannst auch über die [Fernsteuerung](/de/ndi-camera/remote-control/) mit der Taste **Mic** stummschalten.

## Ton in OBS

- **Browser-Quelle**: Aktiviere in den Eigenschaften der Quelle **Audio über OBS steuern**. Der Ton erscheint dann im **Audiomixer** von OBS. Ohne diese Option nimmt OBS den Ton nicht auf.
- **NDI®-Quelle**: Der Ton kommt automatisch mit dem Bild.

:::tip[Ton nicht synchron?]
Wenn der Ton dem Bild voraus- oder hinterherläuft, öffne in OBS die **Erweiterten Audioeigenschaften** (Rechtsklick auf die Quelle im Audiomixer) und passe **Sync Offset** an.
:::

## Ton in anderer Software

- **vMix, Wirecast, TriCaster**: Der NDI-Eingang enthält den Ton.
- **Zoom, Teams, Meet**: siehe [Zoom, Teams, Meet](/de/ndi-camera/zoom-teams-meet/#ton).
- **Browser-Seite**: Blockiert der Browser die automatische Wiedergabe mit Ton, klicke auf **▶ Play**.

Immer noch kein Ton? Siehe [Fehlerbehebung](/de/ndi-camera/troubleshooting/#kein-ton).
