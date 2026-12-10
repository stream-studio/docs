---
title: Kameraeinstellungen
description: Auflösung, Bildrate, Belichtung, Fokus, Weißabgleich, Objektive, Stabilisierung, HDR, Spiegeln und Ausrichtung.
---

Die meisten Einstellungen findest du an zwei Stellen:

- in den **Panel-Chips** über der unteren Leiste (**Kamera**, **Belichtung**, **Zoom**, **Fokus** …): Tippe auf einen Chip, um sein Panel zu öffnen, und noch einmal, um es zu schließen;
- in den **Einstellungen** (der Chip mit dem Zahnrad): Auflösung, Bildrate und Videooptionen.

Alles lässt sich auch über die [Fernsteuerungsseite](/de/ndi-camera/remote-control/) ändern.

## Auflösung

**Einstellungen → Auflösung** (auch erreichbar, indem du während des Livestreams auf die Netzwerkanzeige tippst):

| Option | Wann verwenden |
|---|---|
| **720p · empfohlen** (Standard) | Funktioniert in den meisten WLANs. |
| **1080p · schnelles 5-GHz-WLAN** | Schärfer, braucht ein schnelles 5-GHz-WLAN. |
| **4K · USB-C-Kabel empfohlen** | Am schärfsten, am besten mit einem USB-C-Ethernet-Adapter. Nur verfügbar, wenn das aktuelle Objektiv 4K unterstützt. |

Die Auflösung gilt für alle Ausgänge (NDI®, Browser und RTSP). Höhere Auflösungen sind vor allem bei NDI wichtig, das viel Bandbreite braucht. Siehe [Netzwerk](/de/ndi-camera/network/).

:::tip
Wenn du die [Browser-Quelle in OBS](/de/ndi-camera/obs/) verwendest, stell Breite und Höhe passend ein: 1280 × 720, 1920 × 1080 oder 3840 × 2160.
:::

## Bildrate und Flackern

**Einstellungen → Video → Bildrate**: **25**, **30** (Standard), **50** oder **60 fps**.

Lampen am Stromnetz pulsieren mit der Netzfrequenz. Passt die Bildrate nicht dazu, siehst du eventuell **Flackern** oder Streifen, die durchs Bild laufen.

| Wo du bist | Netzfrequenz | Wähle |
|---|---|---|
| Europa, Afrika, großer Teil Asiens, Australien | 50 Hz | **25** oder **50 fps** |
| Nordamerika, Teile Südamerikas, Japan (Osten: 50 Hz, Westen: 60 Hz) | 60 Hz | **30** oder **60 fps** |

50 und 60 fps ergeben flüssigere Bewegungen, brauchen aber mehr Akku und Bandbreite. Schafft das aktuelle Objektiv die gewählte Bildrate nicht, meldet die App **Diese Kamera ist bei dieser Auflösung auf … fps begrenzt.**

## Belichtung

Tippe auf den Chip **Belichtung**. Es gibt drei Modi:

- **Auto**: Das iPhone passt die Helligkeit selbst an. Mit dem Lineal machst du das Bild heller oder dunkler (**Helligkeit** von −3 bis +3 EV).
- **Sperre**: friert die aktuelle Belichtung ein. Die Helligkeit ändert sich nicht mehr, wenn jemand vor der Kamera vorbeigeht. Ideal für eine feste Einstellung.
- **Manuell**: Stell mit dem Schieberegler die **ISO** (Empfindlichkeit) ein und wähle eine **Verschluss**-Zeit (1/25 bis 1/2000 s). Beim Wechsel zu Manuell startet die App mit den aktuellen automatischen Werten, damit das Bild nicht springt.

:::tip[Verschlusszeit und Flackern]
Bei 50-Hz-Licht nimm **1/50** oder **1/100**. Bei 60-Hz-Licht nimm **1/60** oder **1/120**. Erhöhe die ISO, wenn das Bild zu dunkel ist – aber eine höhere ISO bedeutet mehr Rauschen.
:::

Es werden nur Verschlusszeiten angeboten, die zur Bildrate passen: Bei 50 fps ist zum Beispiel 1/25 nicht verfügbar.

Belichtung und Fokus stehen bei jedem Öffnen der App wieder auf **Auto**.

## Fokus

Tippe auf den Chip **Fokus**:

- **Auto**: Das iPhone hält das Motiv scharf. **Tippe ins Bild**, um auf einen bestimmten Punkt scharfzustellen.
- **Sperre**: Der Fokus bleibt auf der aktuellen Entfernung. Praktisch, wenn sich Personen vor einem festen Motiv bewegen (ein Produkt, ein Whiteboard).
- **Manuell**: Stell die Fokusentfernung mit dem Lineal ein.

Schalte im Panel **Hilfen** das **Fokus-Peaking** ein, um zu sehen, was scharf ist. Siehe [Bildhilfen](/de/ndi-camera/assists/).

## Weißabgleich

Der Weißabgleich sorgt dafür, dass Weiß bei jedem Licht weiß aussieht.

- Standardmäßig regelt das iPhone ihn **automatisch**.
- Auf der [Fernsteuerungsseite](/de/ndi-camera/remote-control/) stellst du mit dem Schieberegler **White balance** eine feste Farbtemperatur zwischen 2500 K (warmes Licht, Glühlampe) und 9000 K (Schatten, kühles Licht) ein; mit der Taste **Auto** geht es zurück zur Automatik.
- Um das Bild etwas wärmer oder kühler zu machen, kannst du auch den Schieberegler **Wärme** im Panel **Look** verwenden. Siehe [Looks und LUTs](/de/ndi-camera/looks-and-luts/).

:::tip
Bei Aufnahmen mit mehreren Kameras stell auf jedem iPhone denselben festen Weißabgleich ein, damit die Farben zusammenpassen.
:::

## Objektive und Zoom

- Chip **Kamera** → **Objektiv**: Wähle zwischen den Objektiven deines iPhone (Weitwinkel, Ultraweitwinkel, Tele … je nach Modell).
- Taste **Kamera wechseln** (unten rechts): Front- ↔ Rückkamera.
- **Zoom**: Nutze die Tasten **Zoom -** / **Zoom +** oder den Chip **Zoom** für ein präzises Lineal.
- Taste **Taschenlampe**: schaltet das Licht des iPhone ein (Rückkamera).

## Folgemodus

Bei iPhones mit kompatibler Frontkamera zeigt das Panel **Kamera** die Option **Folgemodus (hält dich im Bild)**. Ist sie aktiv, folgt dir die Kamera und hält dich im Bild, während du dich bewegst.

## Stabilisierung

**Einstellungen → Video → Stabilisierung**: **Aus** (Standard), **Standard** oder **Kinematisch**.

Die Stabilisierung glättet verwackelte Aufnahmen aus der Hand, **verursacht aber eine kleine Verzögerung** und beschneidet das Bild leicht. Auf einem Stativ lass sie auf **Aus**.

## HDR

**Einstellungen → Video → HDR-Video** erweitert den Bereich zwischen dunklen und hellen Bildteilen, zum Beispiel bei einer Person vor einem Fenster. Nur bei Objektiven und Auflösungen verfügbar, die es unterstützen.

## Spiegeln

**Einstellungen → Video → Frontkamera im Stream spiegeln** (standardmäßig an). Ist die Option an, wird das Bild der Frontkamera gespiegelt gesendet, so wie du dich auf dem iPhone siehst. Schalte sie aus, wenn Text hinter dir (ein Schild, ein Buchtitel) richtig lesbar sein muss.

## Ausrichtung

**Einstellungen → Video → Ausrichtung**:

- **Automatisch**: Der Stream übernimmt die Ausrichtung des iPhone beim Start des Livestreams.
- **Immer Querformat** oder **Immer Hochformat**: Die App bleibt in dieser Ausrichtung.

Sobald der Livestream läuft, ist die Ausrichtung **fixiert**: Der Stream dreht sich nicht, wenn du das iPhone kippst oder flach hinlegst. Um sie zu ändern, beende den Livestream, dreh das iPhone und starte neu.

## Kameraname

**Einstellungen → Gerätename** ist der Name, der in OBS, vMix, Zoom und den NDI-Tools angezeigt wird. Gib bei mehreren Kameras jedem iPhone einen anderen Namen. Siehe [Mehrere Kameras](/de/ndi-camera/multicam/).
