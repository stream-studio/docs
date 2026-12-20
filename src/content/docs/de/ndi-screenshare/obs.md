---
title: OBS Studio
description: Füge Bildschirm, Kamera, Fotos oder PDF deines Handys als NDI®-Quelle in OBS Studio hinzu, mit dem kostenlosen Plugin DistroAV oder auf Android mit dem Web Viewer.
---

OBS Studio empfängt NDI® nicht von selbst: Es braucht das kostenlose Plugin **DistroAV** (früher *obs-ndi*) und die **NDI Runtime**. Du installierst beides einmal, danach erscheint dein Handy in OBS wie jede andere Quelle.

```text
Phone (ScreenShare)  ──Wi-Fi──▶  Router  ──Wi-Fi or cable──▶  Computer (OBS + DistroAV)
```

Auf Android kannst du NDI auch weglassen und den Link des [Web Viewer](/de/ndi-screenshare/web-viewer/) in einer Browser-Quelle nutzen (siehe unten).

## 1. DistroAV und die NDI Runtime installieren

1. Folge der [Installationsanleitung von DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) für dein System (Windows, macOS oder Linux). Sie installiert das Plugin und erklärt, wie du die **NDI Runtime** bekommst.
2. Starte OBS neu.
3. Prüfe: Wenn du unter **Quellen** auf **+** klickst, enthält die Liste jetzt **NDI™ Source**.

:::caution[Windows-Firewall]
Wenn OBS zum ersten Mal NDI empfängt, fragt Windows eventuell, ob der Netzwerkzugriff erlaubt werden soll. Erlaube ihn in **privaten Netzwerken** und stell sicher, dass dein WLAN als **Privates** Netzwerk eingestellt ist, nicht als Öffentliches.
:::

## 2. Die Freigabe auf dem Handy starten

- **iPhone und iPad**: Wähle eine Quelle (zum Beispiel **Bildschirm**) und tippe auf **Starten**, dann im iOS-Menü auf **„Übertragung starten“**. Für Kamera, Fotos und PDF tippe auf **Kamera starten**, **Fotos starten** oder **PDF starten**.
- **Android**: Wähle in der unteren Leiste eine Quelle und tippe auf **Start Streaming**.

Handy und Computer müssen im **selben WLAN** sein.

## 3. Die NDI-Quelle in OBS hinzufügen

1. Klicke unter **Quellen** auf **+** und wähle **NDI™ Source**. Gib ihr einen Namen (zum Beispiel „Handy“) und klicke auf **OK**.
2. Wähle bei **Source name** dein Handy aus:
   - iPhone und iPad: « DEIN-GERÄT (Screenshare) »
   - Android: « DEIN-GERÄT (Android Screen) »
3. Klicke auf **OK**. Das Bild erscheint, und die App zeigt **1** bei **NDI-Empfänger** (Android: **NDI receivers**).

Der Ton (Ton deiner Apps, Mikrofon) kommt mit der NDI-Quelle. Prüfe, ob die Quelle im **Audiomixer** von OBS nicht stummgeschaltet ist.

:::tip[Die Quelle nur einmal hinzufügen]
Lass die NDI-Quelle in deiner Szene. OBS zeigt nichts, solange das Handy nicht teilt, und das Bild kommt zurück, sobald du wieder startest, egal mit welcher Quelle (Bildschirm, Kamera, Fotos oder PDF).
:::

:::tip[Das Bild einpassen]
Klicke mit der rechten Maustaste auf die Quelle, dann auf **Transformieren → An Bildschirm anpassen**. Ein im Hochformat geteilter Handybildschirm ist schmal: Platziere ihn auf einer Seite deiner Szene oder teile auf Android im Querformat (**Landscape**).
:::

## Kein NDI? Der Web Viewer (Android)

Auf Android liefert die App außerdem einen privaten Link für den **Web Viewer**, zum Beispiel `http://192.168.1.42:8080/?k=…`. In OBS:

1. Klicke unter **Quellen** auf **+** und wähle **Browser**.
2. Füge bei **URL** den vollständigen, aus der App kopierten Link ein (mit dem Ende `?k=…`).
3. Stell **Breite** 1920 und **Höhe** 1080 ein (oder 1080 × 1920 für einen Stream im Hochformat).
4. Aktiviere **Audio über OBS steuern**, um den Ton in OBS zu bekommen.

Details unter [Web Viewer](/de/ndi-screenshare/web-viewer/). Auf iPhone und iPad gibt es den Web Viewer nicht.

## Die Quelle erscheint nicht in der Liste?

- Ist die Freigabe auf dem Handy gestartet?
- Selbes WLAN, ohne Client-Isolierung (Gastnetze)?
- Firewall: Ist OBS in privaten Netzwerken erlaubt?
- Auf iPhone und iPad: Ist **Lokales Netzwerk** für ScreenShare in den iOS-**Einstellungen** erlaubt?

Vollständige Checkliste: [Fehlerbehebung](/de/ndi-screenshare/troubleshooting/).
