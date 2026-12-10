---
title: Im Browser ansehen
description: Sieh dir deine iPhone-Kamera in jedem Webbrowser im selben Netzwerk an und teile den Link.
---

Jedes Gerät im selben Netzwerk kann dein iPhone in einem Webbrowser anzeigen: ein Computer, ein Tablet, ein anderes Telefon, ein Smart-TV. Ohne App, ohne Plugin. Das funktioniert auch ohne NDI®.

## Seite öffnen

1. Tippe auf dem iPhone auf **Live**.
2. Öffne auf dem anderen Gerät einen Browser (Chrome, Safari, Edge, Firefox …) und ruf den Link auf, den die App anzeigt, zum Beispiel:

   ```
   http://192.168.1.42:8080
   ```

   Du findest ihn während des Livestreams in der Karte **Software verbinden** und jederzeit unter **Einstellungen → Browser-Seiten → OBS-/Browser-Vorschau**.
3. Das Bild erscheint im Vollbild.

:::note[Screenshot]
<!-- SCREENSHOT: the browser page showing the iPhone camera full screen -->
Screenshot folgt in Kürze.
:::

## Was du auf der Seite sehen kannst

Die Meldungen der Seite sind auf Englisch:

| Meldung | Bedeutung |
|---|---|
| **Connecting…** | Die Seite sucht das iPhone. |
| **Waiting for the live to start…** | Das iPhone wurde gefunden, aber der Livestream läuft noch nicht. Das Bild erscheint von selbst, sobald du auf **Live** tippst. |
| **Camera offline · reconnecting…** | Die Seite erreicht das iPhone nicht (App geschlossen, anderes Netzwerk …). Sie versucht es weiter. |
| Taste **▶ Play** | Dein Browser hat die automatische Wiedergabe mit Ton blockiert. Klicke auf **Play**. |

Du kannst die Seite **vor** dem Start des Livestreams öffnen: Sie wartet und verbindet sich automatisch.

## Link teilen

- Tippe unter **Einstellungen → Browser-Seiten** auf das Teilen-Symbol neben **OBS-/Browser-Vorschau**, um den Link per AirDrop, Nachrichten, E-Mail … zu senden.
- Der Link funktioniert nur für Geräte im **selben lokalen Netzwerk** wie das iPhone. Es ist kein öffentlicher Internet-Link.
- Mehrere Browser können gleichzeitig zuschauen. Jeder Zuschauer braucht etwas Upload-Bandbreite auf dem iPhone, also bleib bei wenigen.

:::tip[Empfang prüfen]
Tippe während des Livestreams oben auf dem Bildschirm auf die Netzwerkanzeige. Der Bereich **Browser-Zuschauer (WebRTC)** zeigt die Anzahl der Zuschauer, die Latenz, den Paketverlust und den Jitter.
:::

## Text ausblenden für eine saubere Anzeige

In OBS zeigt die Seite nie Text an. In einem anderen Browser (zum Beispiel, um die Kamera auf einem Fernseher oder einer Videowand zu zeigen) hängst du `?clean` an den Link an, um die Statusmeldungen auszublenden:

```
http://192.168.1.42:8080/?clean
```

## Siehe auch

- Die Seite in OBS anzeigen: [OBS Studio](/de/ndi-camera/obs/).
- Die Kamera aus einem Browser steuern: [Fernsteuerung](/de/ndi-camera/remote-control/).
