---
title: Fehlerbehebung
description: Lösungen für häufige Probleme. Kamera nicht gefunden, schwarzes Bild, Flackern, Hitze, RTSP-Fehler und Ton.
---

## Kamera wird in OBS, vMix oder Zoom nicht gefunden

Dein iPhone erscheint nicht in der Liste der NDI®-Quellen, oder der Browser-Link lädt nicht.

1. **Läuft der Livestream?** Tippe auf dem iPhone auf **Live**. NDI und RTSP funktionieren nur während des Livestreams.
2. **Ist der Zugriff aufs lokale Netzwerk erlaubt?** Zeigt die App **Lokales Netzwerk blockiert: Ihr Computer sieht dieses iPhone nicht. Einstellungen öffnen**, tippe darauf und schalte dann in den iOS-Einstellungen **Lokales Netzwerk** für die App ein.
3. **Dasselbe Netzwerk?** iPhone und Computer müssen im **selben WLAN** sein (nicht eines im 2,4-GHz-Netz und das andere in einem separaten Gastnetz, und nicht über mobile Daten).
4. **Gast-WLAN oder öffentliches WLAN?** Hotel-, Büro-, Schul- und Gastnetze nutzen oft eine **Client-Isolierung**: Die Geräte sehen sich gegenseitig nicht. Nutze ein anderes Netzwerk, einen eigenen Router oder den persönlichen Hotspot des iPhone.
5. **VPN?** Schalte jedes VPN auf dem Computer und auf dem iPhone aus. Ein VPN kann das lokale Netzwerk verbergen.
6. **Firewall?** Erlaube unter Windows OBS, vMix oder die NDI Tools in **privaten Netzwerken**, wenn Windows fragt. Stell sicher, dass dein WLAN als **Privates** Netzwerk eingestellt ist, nicht als Öffentliches. Prüfe auf dem Mac **Systemeinstellungen → Netzwerk → Firewall** und erlaube OBS unter **Datenschutz & Sicherheit** den Zugriff auf das **Lokale Netzwerk**.
7. **Probier den Browser-Link**: Öffne `http://IP:8080` auf dem Computer. Funktioniert das, ist das Netzwerk in Ordnung und das Problem liegt bei NDI (Plugin, NDI Runtime oder Firewall). Funktioniert es nicht, erreicht der Computer das iPhone überhaupt nicht.
8. **Neu starten**: Schließ die App und öffne sie wieder, und starte OBS / vMix nach der Installation der NDI-Tools neu.

:::tip
Prüfe in OBS mit NDI auch, ob sowohl **DistroAV** als auch die **NDI Runtime** installiert sind. Siehe [OBS Studio](/de/ndi-camera/obs/#du-bevorzugst-ndi).
:::

## Schwarzes Bild in der OBS-Browser-Quelle

- **Der Livestream läuft nicht.** Die Quelle bleibt schwarz, bis du auf **Live** tippst, dann erscheint das Bild von selbst.
- **Falscher Link.** Prüfe die URL in den Eigenschaften der Quelle. Sie muss genau mit **Einstellungen → Browser-Seiten → OBS-/Browser-Vorschau** übereinstimmen. Die IP-Adresse kann sich ändern, wenn sich das iPhone neu mit dem WLAN verbindet.
- **Die App ist im Hintergrund.** Lass Stream Studio NDI Camera auf dem iPhone geöffnet.
- **Aktualisiere die Quelle.** Klicke in den Eigenschaften der Quelle auf **Cache der aktuellen Seite aktualisieren**, oder öffne den Link in einem normalen Browser, um die Statusmeldung zu sehen (**Waiting for the live to start…**, **Camera offline · reconnecting…**).

## Das Bild flackert

Flackern oder durchlaufende Streifen kommen von Lampen, die mit 50 oder 60 Hz betrieben werden.

- Stell die **Bildrate** passend zu deinem Stromnetz ein: **25 oder 50 fps** in Ländern mit 50 Hz (Europa …), **30 oder 60 fps** in Ländern mit 60 Hz (Nordamerika …).
- Nutze bei **manueller** Belichtung eine Verschlusszeit von **1/50 oder 1/100** (50 Hz) bzw. **1/60 oder 1/120** (60 Hz).

Siehe [Kameraeinstellungen](/de/ndi-camera/camera-settings/#bildrate-und-flackern).

## Das Bild friert ein oder verliert Frames

- Schau auf die Netzwerkanzeige. Orange oder Rot bedeutet, dass das Netzwerk nicht mitkommt.
- Senke die Auflösung auf **720p**, nutze **5-GHz-WLAN** oder einen **USB-C-Ethernet-Adapter**.
- Nimm statt NDI lieber den [Browser-Link](/de/ndi-camera/obs/): Er braucht viel weniger Bandbreite.

Siehe [Netzwerk](/de/ndi-camera/network/).

## Das iPhone wird heiß oder der Akku leert sich

Video-Streaming ist anspruchsvoll. Wird das iPhone zu heiß, zeigt die App **Ihr iPhone wird heiß: Hülle entfernen, Helligkeit senken oder an einen kühleren Ort stellen.** Unter 20 % Akku (wenn es nicht lädt) zeigt sie **Akku … %: Schließen Sie Ihr iPhone an.**

- **Schließ das iPhone** bei jedem Livestream, der länger als ein paar Minuten dauert, **ans Stromnetz an**.
- **Nimm die Hülle ab**, damit die Wärme entweichen kann.
- Halte es von direkter Sonne und heißen Lampen fern.
- Senke die **Auflösung** (720p) und die **Bildrate** (25 oder 30 fps).
- Schalte aus, was du nicht brauchst: **HDR-Video**, **Stabilisierung**, aufwendige Looks.
- Auf der [Fernsteuerungsseite](/de/ndi-camera/remote-control/) zeigt **Temp.** den Temperaturzustand (OK, Warm, Hot, Critical).

## Kamera unterbrochen

**Kamera unterbrochen (Anruf oder andere App). Der Stream wird automatisch fortgesetzt.** iOS hat die Kamera pausiert, zum Beispiel während eines Anrufs oder weil eine andere App die Kamera benutzt hat. Der Stream kommt danach von selbst zurück.

:::tip
Schalte bei wichtigen Livestreams **Nicht stören** oder **Flugmodus + WLAN** ein, um Anrufe zu vermeiden.
:::

## RTSP: Fehler 503 oder langsamer Start

- RTSP ist nur verfügbar, **während der Livestream läuft**. Starte zuerst den Livestream.
- Direkt nach dem Start des Livestreams kann der Player einen Fehler wie **503 Service Unavailable** zeigen oder ein paar Sekunden brauchen, bis das Bild erscheint. Warte ein paar Sekunden und öffne den Link erneut.
- Prüfe den Link: `rtsp://IP:8554/preview`, mit der IP aus der App.
- Manche Player puffern standardmäßig mehrere Sekunden. Unter [RTSP und VLC](/de/ndi-camera/rtsp-vlc/) findest du einen ffplay-Befehl mit geringer Verzögerung.

## Kein Ton

- Prüfe, ob die **Mikrofontaste** nicht rot ist (stummgeschaltet).
- Prüfe, ob die App **Zugriff aufs Mikrofon** hat: iOS **Einstellungen → Datenschutz & Sicherheit → Mikrofon**.
- Prüfe im Panel **Audio** das gewählte **Microphone** und beobachte die Pegelanzeige, während du sprichst.
- **OBS-Browser-Quelle**: Aktiviere **Audio über OBS steuern** und prüfe, ob die Quelle im Audiomixer nicht stummgeschaltet ist.
- **Browser**: Klicke auf **▶ Play**, wenn es erscheint.
- **AirPods**: Stell sicher, dass sie mit dem iPhone verbunden sind, nicht mit dem Computer.

Siehe [Audio](/de/ndi-camera/audio/).

## Kommst du nicht weiter?

Tippe in der App auf **Einstellungen → Support**, um uns zu kontaktieren. Nenn uns dein iPhone-Modell, die Software, die du nutzt (OBS, vMix …), und ob das iPhone über WLAN oder Kabel verbunden ist.
