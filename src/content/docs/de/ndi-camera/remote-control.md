---
title: Fernsteuerung
description: Steuere deine iPhone-Kamera von einem Tablet, einem zweiten Telefon oder einem Computer aus über die Seite /control.
---

Steht dein iPhone erst einmal auf dem Stativ, musst du es nicht mehr anfassen. Öffne die **Fernsteuerungsseite** auf einem beliebigen Gerät im selben Netzwerk und steuere alles von dort.

## Fernsteuerung öffnen

1. Öffne Stream Studio NDI Camera auf dem iPhone (der Livestream muss nicht laufen).
2. Öffne auf einem Tablet, einem anderen Telefon oder einem Computer **im selben Netzwerk** den Link unter **Einstellungen → Browser-Seiten → Fernsteuerung**, zum Beispiel:

   ```
   http://192.168.1.42:8080/control
   ```

   Während des Livestreams steht er auch in der Karte **Software verbinden**.

:::note[Screenshot]
<!-- SCREENSHOT: the remote control page on a phone, with the preview, ON AIR badge, battery and the controls -->
Screenshot folgt in Kürze.
:::

:::tip[Zum Home-Bildschirm hinzufügen]
Öffne die Seite auf einem iPad oder iPhone in Safari und tippe auf **Teilen → Zum Home-Bildschirm**. Sie öffnet sich dann wie eine App, im Vollbild.
:::

## Was du tun kannst

Die Fernsteuerungsseite ist auf Englisch; die Bezeichnungen unten entsprechen dem, was du dort siehst.

### Livestream und Status

- **Start live / Stop live**. Beim Beenden wird zur Sicherheit nachgefragt (**Stop the live?**).
- **Badge** neben dem Kameranamen: **OFF**, **LIVE**, **ON AIR** (Tally rot), **PREVIEW** (Tally grün) oder **PAUSED** (Kamera unterbrochen, zum Beispiel durch einen Anruf).
- **Battery**: Akkustand, mit einem ⚡ beim Laden.
- **NDI**: Anzahl der NDI®-Empfänger. **Browsers**: Anzahl der Browser-Zuschauer.
- **Quality**: die aktuelle Auflösung (720p, 1080p, 4K).
- **Temp.**: der Temperaturzustand des iPhone (**OK**, **Warm**, **Hot**, **Critical**).

### Vorschau

Eine Live-Vorschau der Kamera, mit rotem oder grünem Rahmen passend zum Tally. Sie startet mit dem Livestream (**Live is off · the preview starts with the live**). Deaktiviere unten **Show preview**, um Akku und Bandbreite zu sparen.

### Kamera

- **⇄ Camera**: zwischen Front- und Rückkamera wechseln.
- **Torch**: Licht ein- oder ausschalten (wenn die Kamera eines hat).
- **Mic**: Mikrofon stumm- oder einschalten (**Mic on** / **Mic off**).
- **Lens**: Objektiv wählen (Weitwinkel, Ultraweitwinkel, Tele … je nach iPhone).
- Schieberegler **Zoom**.
- Schieberegler **Exposure** (Helligkeit im Modus Auto) und **Exposure mode**: **Auto**, **Lock** oder **Manual**. In Manual stellst du **ISO** und **Shutter**-Zeit ein.
- **Focus**: **Auto**, **Lock** oder **Manual** mit einem Schieberegler.
- **White balance**: ein Schieberegler für die Farbtemperatur in Kelvin (2500 K bis 9000 K) und eine Taste **Auto**.

### Look

- **Look**-Presets: Natural, Vivid, Warm, Cool, Film, B&W, Noir.
- **LUT**: eine der auf dem iPhone importierten LUTs wählen oder **None**.
- **Skin smoothing** (Hautglättung).

### Video

- **Frame rate**: 25, 30, 50 oder 60 fps.
- **Stabilization**: Off, Standard oder Cinematic.
- **HDR**, **Mirror front** und **Center Stage** (wenn dein iPhone sie unterstützt).

Alle diese Einstellungen werden in [Kameraeinstellungen](/de/ndi-camera/camera-settings/) und [Looks und LUTs](/de/ndi-camera/looks-and-luts/) erklärt.

## Tipps

- Nimm ein **Tablet oder ein zweites Telefon** als Fernbedienung: Es passt neben deinen Computer oder am Set in deine Hand.
- Das Gerät muss im **selben Netzwerk** wie das iPhone sein. Siehst du **Camera unreachable · reconnecting…**, prüfe das WLAN und ob die App auf dem iPhone geöffnet ist.
- Mehrere Personen können die Fernsteuerung gleichzeitig öffnen. Jede Änderung wird allen angezeigt.
- Änderungen am iPhone erscheinen auch auf der Fernsteuerungsseite.
- Lass die App auf dem iPhone im Vordergrund. Geht die App in den Hintergrund, während kein Livestream läuft, trennt sich die Seite, bis du die App wieder öffnest.
