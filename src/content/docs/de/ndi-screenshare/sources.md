---
title: Die vier Quellen
description: Teile deinen Bildschirm, deine Kamera mit Ton, eine Foto-Diashow oder PDF-Folien als NDI®-Quelle, auf iPhone, iPad und Android.
---

NDI ScreenShare sendet **jeweils eine Quelle**. Wähle sie vor dem Start: Solange du live bist, ist die Quellenauswahl gesperrt (**Beende die Übertragung, um die Quelle zu wechseln.** auf dem iPhone, **Stop streaming to change the source.** auf Android).

Egal welche Quelle, deine Software sieht **dieselbe NDI-Quelle**: Du kannst vom Bildschirm zu einem PDF wechseln, ohne OBS oder vMix anzufassen.

## Bildschirm

Alles auf deinem Bildschirm: Apps, Spiele, Präsentationen, mit dem Ton deiner Apps.

### Auf iPhone und iPad

1. Wähle die Kachel **Bildschirm** und tippe auf **Starten**.
2. Das iOS-Übertragungsmenü öffnet sich. Wähle **ScreenShare**.
3. Um auch deine Stimme zu senden, schalte in diesem Menü das **Mikrofon** ein.
4. Tippe auf **„Übertragung starten“**. Nach einem kurzen Countdown wird alles auf deinem Bildschirm gesendet.

Du kannst die App jetzt verlassen und die App öffnen, die du zeigen willst: Der Bildschirm wird weiter geteilt. Zum Beenden kehre zu ScreenShare zurück und tippe auf **Stoppen**, oder tippe oben auf dem Bildschirm auf die rote Anzeige und beende die Übertragung.

:::caution[Schwarzes Bild in manchen Apps]
Apps, die ihre Videos schützen (die meisten Streamingdienste), senden ein schwarzes Bild: Das ist ihr Kopierschutz, kein Fehler.
:::

### Auf Android

1. Wähle in der unteren Leiste **Screen** (Bildschirm).
2. Wähle **Portrait** (Hochformat) oder **Landscape** (Querformat), je nachdem, wie du das Handy halten wirst.
3. Tippe auf **Start Streaming**.
4. Beim ersten Mal erklärt der Bildschirm **Sound of your apps** (Ton deiner Apps), warum Android die Mikrofonberechtigung braucht, um den Ton deiner Apps aufzunehmen. Es wird nichts aufgezeichnet: Der Ton geht direkt an deinen Empfänger. Tippe auf **Allow** oder auf **Continue without sound** (ohne Ton fortfahren), um nur das Bild zu teilen.
5. Bestätige die Android-Abfrage zur Bildschirmaufnahme.

Solange du live bist, bleibt eine Mitteilung (**Sharing your screen**) sichtbar; ihre Taste **Stop** beendet den Stream. Android kann die Aufnahme auch selbst beenden, zum Beispiel über die Anzeige in der Statusleiste oder wenn du das Handy sperrst.

:::note
Manche Apps erlauben Android nicht, ihren Ton oder ihr Bild aufzunehmen. Sie bleiben dann im Stream stumm oder schwarz.
:::

## Kamera

Die Front- oder Rückkamera, live in 1080p, mit dem Mikrofon des Handys.

1. Wähle **Kamera** (Android: **Camera**).
2. Wähle **Frontkamera** oder **Rückkamera** (Android: **Front camera** oder **Back camera**). Wähle auf Android außerdem **Portrait** oder **Landscape**.
3. Wähle **Ton an** oder **Ton aus** (Android: **Sound on** oder **Sound off**).
4. Tippe auf **Kamera starten** (iPhone/iPad) oder **Start Streaming** (Android). Die Vorschau erscheint, sobald die Übertragung startet.

Beim ersten Mal fragt die App nach Zugriff auf **Kamera** und **Mikrofon**. Lehnst du das Mikrofon ab, kannst du trotzdem ohne Ton streamen; die App zeigt **Ton aktivieren** (Android: **Enable sound**), damit du es später erlauben kannst. Wurde der Kamerazugriff abgelehnt, zeigt die App **Für diese Quelle wird Zugriff auf die Kamera benötigt. Du kannst ihn in den App-Einstellungen erlauben.** mit einer Taste, die die Einstellungen öffnet.

:::tip[Profi-Kamerasteuerung gesucht?]
Für manuellen Fokus und Belichtung, Weißabgleich, Zoom und 4K nutze unsere App [NDI Camera](/de/ndi-camera/).
:::

## Fotos

Eine Diashow, die du vom Handy aus steuerst.

1. Wähle **Fotos** (Android: **Photos**), dann **Fotos auswählen** (Android: **Choose photos**), und wähle sie in deiner Mediathek oder Galerie aus.
2. Tippe auf **Fotos starten** (iPhone/iPad) oder **Start Streaming** (Android).
3. Wechsle das Foto mit **Zurück** und **Weiter** (Android: **Previous** und **Next**). Der Zähler zeigt, wo du gerade bist, zum Beispiel **Foto 2 / 8**.

Jedes Foto wird in **1920 × 1080** gesendet, zentriert auf schwarzem Hintergrund (Fotos im Hochformat bekommen schwarze Balken an den Seiten). Mit **Fotos ändern** (Android: **Change photos**) wählst du eine andere Auswahl.

## PDF

Präsentiere ein PDF wie Folien: Blättere auf dem Handy um, der Empfänger zeigt die aktuelle Seite in 1080p.

1. Wähle **PDF**, dann **PDF öffnen** (Android: **Open a PDF**), und wähle deine Datei aus (App „Dateien“, Google Drive …).
2. Tippe auf **PDF starten** (iPhone/iPad) oder **Start Streaming** (Android).
3. Blättere mit **Zurück** und **Weiter** um (**Seite 3 / 12**).

Jede Seite wird in **1920 × 1080** gesendet, zentriert im Bild (weiße Balken auf iPhone und iPad, schwarze Balken auf Android). Exportiere deine Folien aus PowerPoint, Keynote oder Google Präsentationen im Format **16:9** als PDF, damit sie das ganze Bild ausfüllen. Mit **Anderes PDF öffnen** (Android: **Open another PDF**) wechselst du die Datei.

Siehst du **Dieses PDF konnte nicht geöffnet werden (geschützte oder beschädigte Datei).**, entferne den Passwortschutz oder exportiere das PDF erneut.

## Gut zu wissen

- **Auf iPhone und iPad** werden Kamera, Fotos und PDF von der App selbst gesendet: Lass ScreenShare **geöffnet und im Vordergrund**. Nur die Quelle **Bildschirm** funktioniert weiter, wenn du die App verlässt.
- **Auf Android** streamt jede Quelle im Hintergrund weiter. Die Mitteilung zeigt, was gesendet wird (**Sharing your screen**, **Streaming your camera**, **Streaming photos / PDF**), und hat eine Taste **Stop**.
- Die Gratisversion fügt jeder Quelle ein Wasserzeichen hinzu. Siehe [ScreenShare Pro](/de/ndi-screenshare/pro/).
