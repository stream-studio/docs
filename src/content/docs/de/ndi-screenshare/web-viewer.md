---
title: Web Viewer (Android)
description: Sieh dir den Stream deines Android-Handys in jedem Webbrowser oder in einer OBS-Browser-Quelle an, mit einem privaten Link. Kein NDI® nötig.
---

:::note[Nur Android]
Der Web Viewer ist in **NDI ScreenShare für Android** verfügbar. Auf iPhone und iPad gibt es ihn nicht: Nutze dort NDI® ([OBS Studio](/de/ndi-screenshare/obs/), [vMix und Wirecast](/de/ndi-screenshare/vmix-wirecast/)).
:::

Der **Web Viewer** zeigt deinen Stream in einem Webbrowser, gleichzeitig mit NDI. Nichts zu installieren: Er funktioniert in Chrome, Edge, Safari oder Firefox auf einem Computer, einem Tablet oder einem anderen Handy sowie in einer **OBS-Browser-Quelle**. Praktisch, wenn NDI nicht verfügbar ist oder um den Stream jemandem im Raum zu zeigen.

## Dein privater Link

Die Karte **Web Viewer** in der App zeigt deinen Link, zum Beispiel:

```text
http://192.168.1.42:8080/?k=Ab3dEf…
```

- `192.168.1.42` ist die Adresse des Handys in deinem WLAN.
- `8080` ist der Port des Web Viewer.
- `?k=…` ist dein **privater Schlüssel**. **Private link: only people with this link can watch.** (Nur wer diesen Link hat, kann zuschauen.) Ohne den Schlüssel zeigt der Browser nur **Access key required**.

Der Link funktioniert, solange du streamst. Er bleibt von einer Sitzung zur nächsten gleich, du kannst ihn also in OBS oder als Lesezeichen speichern. Bekommt das Handy eine neue Adresse im Netzwerk (neues WLAN, Router-Neustart), ändert sich der Anfang des Links: Kopiere ihn erneut.

:::tip[Den Schlüssel behalten]
Kopiere immer den **vollständigen** Link mit der Taste **Copy** (Kopieren). Entferne nicht das Ende `?k=…`.
:::

## Im Browser ansehen

1. Starte auf dem Handy das Streaming (**Start Streaming**).
2. Tippe in der Karte **Web Viewer** auf **Copy** und sende den Link an den Computer (E-Mail, Messenger …), oder tippe ihn ab.
3. Öffne den Link in einem Browser auf einem Gerät im **selben WLAN**.
4. Das Bild erscheint. Zeigt der Browser **▶ Click to Play**, klicke darauf (Browser blockieren die Wiedergabe mit Ton manchmal, bis du klickst).

Die Karte zeigt, wie viele Zuschauer verbunden sind (**1 viewer connected**), und unter der Vorschau erscheint der Zähler **Web viewers**. Bis zu **4 Zuschauer** können gleichzeitig zusehen.

## In OBS nutzen (ohne NDI)

1. Klicke unter **Quellen** auf **+** und wähle **Browser**.
2. Füge bei **URL** den vollständigen Link ein.
3. Stell **Breite** und **Höhe** passend zum Stream ein: **1920 × 1080** im Querformat sowie für Fotos und PDF, **1080 × 1920** für Bildschirm oder Kamera im Hochformat.
4. Aktiviere **Audio über OBS steuern**, um den Ton in OBS zu bekommen.
5. Klicke auf **OK**.

Derselbe Link funktioniert in vMix als Eingang vom Typ **Web Browser**.

## Einen neuen Link erstellen

Du hast den Link weitergegeben und willst den Zugang wieder sperren? Beende das Streaming und tippe dann in der Karte Web Viewer auf **New link** (Neuer Link). Der alte Link funktioniert nicht mehr. (**New link** ist während des Streamings deaktiviert.) Denk daran, die URL in OBS zu aktualisieren.

## Web Viewer oder NDI?

| | Web Viewer | NDI® |
|---|---|---|
| **Installation auf dem Computer** | Nichts | DistroAV + NDI Runtime für OBS; nichts für vMix, Wirecast |
| **Funktioniert in** | Jedem Browser, OBS-Browser-Quelle, vMix Web Browser | OBS (mit DistroAV), vMix, Wirecast, NDI Tools … |
| **Netzwerk** | Sparsamer (komprimiertes Video) | Braucht mehr Bandbreite |
| **Verzögerung** | Gering | Am geringsten |
| **Zuschauer** | Bis zu 4 | Mehrere NDI-Empfänger |

## Wenn es nicht funktioniert

- **Connect your phone to Wi-Fi to get the Web Viewer link.** Das Handy ist nicht im WLAN: Der Web Viewer funktioniert nur in einem lokalen Netzwerk.
- **Access key required**: Der Link wurde abgeschnitten. Kopiere den vollständigen Link erneut aus der App.
- **Disconnected. Reconnecting...**: Das Streaming wurde beendet, oder das Handy hat das WLAN verloren. Starte das Streaming erneut; die Seite verbindet sich von selbst wieder.
- Die Seite lädt überhaupt nicht: Prüfe, ob der Computer im **selben WLAN** ist und das Netzwerk die Geräte nicht voneinander isoliert (Gast-WLAN). Siehe [Fehlerbehebung](/de/ndi-screenshare/troubleshooting/).
