---
title: NDI ScreenShare
description: Sende Bildschirm, Kamera, Fotos oder ein PDF deines Handys als NDI®-Quelle über WLAN an OBS, vMix oder Wirecast. Ohne Kabel, ohne Capture-Karte.
sidebar:
  label: Übersicht
---

**NDI ScreenShare** (auf iPhone und iPad heißt die App **ScreenShare**) macht dein Handy zu einer NDI®-Quelle in deinem lokalen Netzwerk. Dein Computer empfängt das Bild über WLAN, ohne Kabel und ohne Capture-Karte, in OBS Studio, vMix, Wirecast oder jeder App, die NDI empfängt.

## Vier Quellen, eine App

Wähle, was gesendet wird. Deine Produktionssoftware sieht immer **dieselbe NDI-Quelle**, egal was du teilst.

| Quelle | Was sie sendet | Ton |
|---|---|---|
| **Bildschirm** | Alles auf deinem Bildschirm: Apps, Spiele, Präsentationen | Ton deiner Apps (und auf dem iPhone deine Stimme, wenn du das Mikrofon einschaltest) |
| **Kamera** | Front- oder Rückkamera, live, in 1080p | Mikrofon des Handys (optional) |
| **Fotos** | Eine Diashow mit Fotos aus deiner Mediathek, in 1080p | Keiner |
| **PDF** | Deine Folien, Seite für Seite, in 1080p | Keiner |

Details zu jeder Quelle: [Die vier Quellen](/de/ndi-screenshare/sources/).

## iPhone/iPad oder Android: die Unterschiede

| | iPhone und iPad | Android |
|---|---|---|
| **Name der App** | ScreenShare | NDI ScreenShare |
| **Name der NDI-Quelle** | « DEIN-GERÄT (Screenshare) » | « DEIN-GERÄT (Android Screen) » |
| **Bildschirmfreigabe starten** | Über das iOS-Menü **„Übertragung starten“** | Taste **Start Streaming**, dann die Android-Abfrage zur Bildschirmaufnahme |
| **Bildschirmfreigabe im Hintergrund** | Ja, du kannst die App verlassen | Ja, eine Mitteilung zeigt an, dass du live bist |
| **Kamera, Fotos, PDF** | App geöffnet lassen | Laufen im Hintergrund weiter |
| **Web Viewer (Browser-Link)** | Nein | Ja, siehe [Web Viewer](/de/ndi-screenshare/web-viewer/) |

Der erste Teil des NDI-Quellennamens ist der Netzwerkname deines Geräts, er ist also von Handy zu Handy verschieden. Der Teil in Klammern ist immer gleich.

## Was du brauchst

- Ein Handy oder Tablet mit installierter App: iPhone oder iPad mit iOS 17.5 oder neuer, oder Android 12 oder neuer.
- Einen Computer im **selben Netzwerk** wie das Handy (selbes WLAN, idealerweise 5 GHz; der Computer kann auch per Kabel mit demselben Router verbunden sein).
- NDI auf dem Computer:
  - **OBS Studio**: das kostenlose Plugin **DistroAV** und die **NDI Runtime**. Siehe [OBS Studio](/de/ndi-screenshare/obs/).
  - **vMix** und **Wirecast**: nichts zu installieren, sie empfangen NDI von Haus aus. Siehe [vMix und Wirecast](/de/ndi-screenshare/vmix-wirecast/).
- Wenn die App fragt, erlaube **Lokales Netzwerk** (iPhone/iPad). Ohne diese Berechtigung kann dein Computer das Handy nicht finden.

## Schnellstart

### Auf iPhone und iPad

1. Öffne **ScreenShare**. Beim ersten Mal fragt die Einführung nach dem Zugriff auf das **Lokale Netzwerk**: Tippe auf **Lokales Netzwerk erlauben**.
2. Verbinde iPhone und Computer mit demselben WLAN.
3. Wähle die Kachel **Bildschirm** und tippe auf **Starten**. Das iOS-Übertragungsmenü öffnet sich: Wähle **ScreenShare**, schalte das Mikrofon ein, wenn du deine Stimme senden willst, und tippe dann auf **„Übertragung starten“**.
4. Füge auf dem Computer eine NDI-Quelle hinzu und wähle « DEIN-GERÄT (Screenshare) ». In OBS: **Quellen → + → NDI™ Source**. Siehe [OBS Studio](/de/ndi-screenshare/obs/).
5. Die App zeigt **LIVE** und die Anzahl der **NDI-Empfänger**. Du bist live!

Zum Beenden tippe in der App auf **Stoppen** oder oben auf dem Bildschirm auf die rote Aufnahmeanzeige.

### Auf Android

1. Öffne **NDI ScreenShare** und wähle in der unteren Leiste **Screen** (Bildschirm).
2. Verbinde Handy und Computer mit demselben WLAN.
3. Wähle **Portrait** (Hochformat) oder **Landscape** (Querformat) und tippe dann auf **Start Streaming** (Streaming starten).
4. Beim ersten Mal erklärt die App **Sound of your apps** (Ton deiner Apps): Tippe auf **Allow**, um den Ton deiner Apps zu senden, oder auf **Continue without sound** (ohne Ton fortfahren). Bestätige dann die Android-Abfrage zur Bildschirmaufnahme.
5. Füge auf dem Computer eine NDI-Quelle hinzu und wähle « DEIN-GERÄT (Android Screen) ». Kein NDI in deiner Software? Nutze stattdessen den Link des [Web Viewer](/de/ndi-screenshare/web-viewer/).
6. Die App zeigt die Anzahl der **NDI receivers** (NDI-Empfänger) und **Web viewers** (Web-Zuschauer). Solange du live bist, bleibt eine Mitteilung sichtbar, mit einer Taste **Stop**.

:::tip[„Nicht stören“ aktivieren]
Wenn du deinen Bildschirm teilst, werden auch eingehende Mitteilungen gesendet. Aktiviere **„Nicht stören“**, bevor du live gehst.
:::

:::note[Gratisversion]
Die App ist kostenlos und jede Quelle funktioniert. Die Gratisversion fügt dem Bild ein Wasserzeichen hinzu; [ScreenShare Pro](/de/ndi-screenshare/pro/) entfernt es.
:::

## Nächste Schritte

- [OBS Studio](/de/ndi-screenshare/obs/): DistroAV installieren und die NDI-Quelle hinzufügen.
- [vMix und Wirecast](/de/ndi-screenshare/vmix-wirecast/): einen NDI-Eingang hinzufügen.
- [Web Viewer](/de/ndi-screenshare/web-viewer/) (Android): in jedem Browser ansehen oder in OBS ohne NDI.
- [Fehlerbehebung](/de/ndi-screenshare/troubleshooting/): Quelle nicht sichtbar, Verzögerung, kein Ton, Wasserzeichen.

---

NDI® ist eine eingetragene Marke der Vizrt NDI AB.
