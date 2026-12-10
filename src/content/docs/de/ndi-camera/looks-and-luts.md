---
title: Looks und LUTs
description: Farb-Presets, Anpassungen, Hautglättung und Import deiner eigenen .cube-LUT.
---

Das Panel **Look** verändert die Farben deines Bildes. Looks werden auf **alles angewendet, was du sendest** (NDI®, Browser, RTSP), und du siehst das Ergebnis in der Vorschau auf dem iPhone.

Tippe auf den Chip **Look**, um das Panel zu öffnen.

:::note[Screenshot]
<!-- SCREENSHOT: the Look panel open on the iPhone, with presets, sliders and the LUT menu -->
Screenshot folgt in Kürze.
:::

## Presets

Tippe auf ein Preset: **Natürlich** (kein Effekt), **Lebendig**, **Warm**, **Kühl**, **Film**, **S/W**, **Noir**.

## Anpassungen

Verfeinere das Bild mit den Schiebereglern:

- **Kontrast**
- **Sättigung** (Farbintensität)
- **Helligkeit**
- **Wärme** (kühlere / wärmere Farben)

Der Pfeil neben jedem Schieberegler setzt ihn zurück. Die Taste **Zurücksetzen** stellt den ganzen Look wieder neutral.

## Hautglättung

Der Schieberegler **Hautglättung** macht die Haut weicher und hellt das Bild leicht auf. Schon wenig bewirkt viel: Fang niedrig an.

## LUT importieren

Eine LUT (Look-Up Table) ist ein als Datei gespeichertes Color Grading, oft in DaVinci Resolve, Premiere oder Final Cut erstellt. Die App akzeptiert **3D-LUTs im Format `.cube`**.

1. Speichere die `.cube`-Datei auf deinem iPhone, zum Beispiel in der App **Dateien** (AirDrop, iCloud Drive, E-Mail-Anhang …).
2. Tippe im Panel **Look** auf die Taste **LUT: keine**.
3. Wähle **.cube-LUT importieren…** und dann die Datei.
4. Die LUT wird angewendet. Mit dem Schieberegler neben ihrem Namen stellst du die **Intensität** ein (von keiner bis voll).

Importierte LUTs bleiben auf dem iPhone. Öffne dasselbe Menü, um zwischen ihnen zu wechseln, wähle **Keine**, um die LUT auszuschalten, oder lösche die aktuelle mit **… löschen**.

:::caution
Wenn du **Diese Datei ist keine gültige 3D-.cube-LUT.** siehst, ist die Datei wahrscheinlich eine 1D-LUT oder ein anderes Format. Exportiere sie erneut als 3D-LUT im Format `.cube`.
:::

:::tip[Look und LUT per Fernsteuerung]
Auf der [Fernsteuerungsseite](/de/ndi-camera/remote-control/) kannst du Presets wechseln, eine importierte LUT wählen und die Hautglättung einstellen, ohne das iPhone anzufassen.
:::

## Mehrere Kameras angleichen

Wenn du mit mehreren iPhones filmst (oder mit einem iPhone und einer anderen Kamera):

1. Stell auf jeder Kamera dieselbe **Bildrate** und einen festen **Weißabgleich** ein. Siehe [Kameraeinstellungen](/de/ndi-camera/camera-settings/).
2. Nutze die Belichtung **Sperre** oder **Manuell**, damit die Helligkeit nicht wandert.
3. Wende auf jedem iPhone **denselben Look oder dieselbe LUT** an.
4. Vergleiche die Kameras in deiner Software nebeneinander und passe **Wärme** und **Helligkeit** an jeder an, bis sie übereinstimmen.

Dein Look wird gespeichert: Beim nächsten Öffnen der App ist er noch da.
