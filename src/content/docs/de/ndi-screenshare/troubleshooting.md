---
title: Fehlerbehebung
description: NDI®-Quelle in OBS oder vMix nicht sichtbar, Verzögerung und Bildqualität, kein Ton, schwarzes Bild, Wasserzeichen nach dem Kauf von Pro noch da.
---

## Die NDI-Quelle erscheint nicht

Dein Handy ist nicht in der Liste der NDI®-Quellen von OBS, vMix oder Wirecast. Prüfe diese Punkte der Reihe nach.

1. **Ist die Freigabe gestartet?** Die Quelle existiert nur, solange die App streamt: Die App zeigt **LIVE** (iPhone/iPad) oder den Stream-Timer (Android).
2. **Dasselbe Netzwerk?** Handy und Computer müssen im **selben WLAN** und im selben Subnetz sein. Nicht eines im Haupt-WLAN und das andere in einem Gastnetz, und nicht das Handy über mobile Daten. Ein Computer, der per Kabel am **selben Router** hängt, ist in Ordnung.
3. **Gast-WLAN, Hotel-, Büro- oder Schulnetz?** Diese Netze nutzen oft eine **Client-Isolierung** (oder „AP-Isolierung“): Die Geräte sehen sich gegenseitig nicht. Nutze ein anderes Netzwerk, einen eigenen Router oder schalte die Isolierung in den Router-Einstellungen aus.
4. **Lokales Netzwerk erlaubt? (iPhone und iPad)** Öffne in iOS **Einstellungen → Datenschutz & Sicherheit → Lokales Netzwerk** und schalte **ScreenShare** ein. Ohne diese Berechtigung kann der Computer das iPhone nicht sehen.
5. **Firewall auf dem Computer?**
   - **Windows**: Erlaube OBS, vMix oder die NDI Tools in **privaten Netzwerken**, wenn Windows fragt, und stell deine WLAN- oder Ethernet-Verbindung als **Privates** Netzwerk ein, nicht als Öffentliches. Auch Firewalls von Antivirenprogrammen anderer Hersteller können NDI blockieren.
   - **Mac**: Erlaube unter **Systemeinstellungen → Netzwerk → Firewall** eingehende Verbindungen für OBS. Erlaube OBS unter **Systemeinstellungen → Datenschutz & Sicherheit → Lokales Netzwerk**.
6. **VPN?** Schalte jedes VPN auf dem Computer und auf dem Handy aus: Es kann das lokale Netzwerk verbergen.
7. **OBS: Ist DistroAV mit der NDI Runtime installiert?** Ohne sie gibt es in OBS keine **NDI™ Source**. Siehe [OBS Studio](/de/ndi-screenshare/obs/).
8. **Neu starten**: Beende die Freigabe in der App und starte sie neu, und starte OBS oder vMix neu.

### Erkennung im Netzwerk blockiert (mDNS / Bonjour)

NDI findet Quellen automatisch über **mDNS** (Bonjour), ein Multicast-Protokoll. Manche Router, Mesh-Systeme oder verwaltete Netzwerke blockieren Multicast, sodass die Quelle nie auftaucht, obwohl das Netzwerk funktioniert.

- Such in den Router-Einstellungen nach Optionen wie **Multicast**, **IGMP Snooping** oder **mDNS / Bonjour** und erlaube sie.
- **Die IP-Adresse des Handys von Hand hinzufügen.** Finde die IP-Adresse des Handys heraus (Android: Sie steht am Anfang des Web-Viewer-Links; iPhone: **Einstellungen → WLAN → ⓘ** neben deinem Netzwerk). Dann:
  - Öffne im **NDI Access Manager** (in den kostenlosen NDI Tools) **Remote Sources** und füge die IP-Adresse des Handys hinzu;
  - in OBS mit DistroAV: Trage die IP-Adresse in der Plugin-Einstellung **extra IPs** ein (DistroAV-Einstellungen im Menü **Werkzeuge**) und starte OBS dann neu.
- **Android, Schnelltest**: Öffne den Link des [Web Viewer](/de/ndi-screenshare/web-viewer/) auf dem Computer. Erscheint das Bild, ist das Netzwerk in Ordnung und das Problem liegt bei der NDI-Erkennung oder der Firewall.

## Verzögerung, Ruckeln oder schlechte Qualität

NDI sendet Video in hoher Qualität und braucht ein schnelles, stabiles Netzwerk.

- Nutze **5-GHz-WLAN** (oder Wi-Fi 6), nah am Router. Meide überlastete 2,4-GHz-Netze.
- **Schließ den Computer per Kabel an den Router an**: Dann nutzt nur das Handy das WLAN.
- Vermeide gleichzeitigen starken Datenverkehr (Downloads, Cloud-Backups, Videoanrufe im selben WLAN).
- Lass das Handy **am Ladegerät** und nicht zu heiß werden: Ein heißes Handy drosselt seine Leistung.
- **Fotos** und **PDF** senden ein festes Bild in 1080p: Sie brauchen viel weniger Bandbreite als Bildschirm oder Kamera.
- Auf Android ist der [Web Viewer](/de/ndi-screenshare/web-viewer/) in einem schwachen Netzwerk sparsamer als NDI.
- Skaliere die Quelle in der Software auf dem Computer auf ihre echte Größe: Ein Handybildschirm im Hochformat, der auf Vollbild gestreckt wird, wirkt unscharf.

## Kein Ton

**Bildschirm auf iPhone und iPad**

- Der Ton deiner Apps wird automatisch gesendet. Für deine **Stimme** schalte das **Mikrofon** im iOS-Übertragungsmenü ein (tippe auf **Starten**, dann auf die Mikrofontaste), bevor du auf **„Übertragung starten“** tippst.
- Prüfe die Lautstärke der App, die du teilst, und dass der Stummmodus sie nicht stummschaltet.

**Bildschirm auf Android**

- Android braucht die Mikrofonberechtigung, um den Ton deiner Apps aufzunehmen. Hast du **Continue without sound** gewählt, erlaube das Mikrofon für NDI ScreenShare in den Android-**Einstellungen → Apps → NDI ScreenShare → Berechtigungen** und starte das Streaming dann neu.
- Manche Apps erlauben keine Aufnahme ihres Tons: Sie bleiben im Stream stumm.

**Kamera**

- Prüfe, ob **Ton an** (Android: **Sound on**) ausgewählt ist. Zeigt die App **Ton aktivieren** (Android: **Enable sound**) oder **Kein Ton: Das Mikrofon ist nicht erlaubt.**, tippe darauf oder erlaube das Mikrofon in den Einstellungen des Handys.

**Fotos und PDF** senden keinen Ton.

**In deiner Software**

- OBS: Prüfe, ob die Quelle im **Audiomixer** nicht stummgeschaltet ist. Aktiviere beim Web Viewer in der Browser-Quelle **Audio über OBS steuern**.
- vMix: Prüfe, ob der Ton des Eingangs eingeschaltet ist.

## Schwarzes Bild

- **Apps, die ihre Videos schützen** (die meisten Streamingdienste), senden ein schwarzes Bild: Das ist ihr Kopierschutz, kein Fehler.
- **iPhone und iPad**: Wurde ScreenShare im iOS-Übertragungsmenü nicht ausgewählt, wird nichts gesendet. Tippe auf **Starten**, wähle **ScreenShare** und dann **„Übertragung starten“**.
- **Android**: Manche Apps verbergen ihren Inhalt vor der Bildschirmaufnahme (Banking-Apps, geschützte Videos).

## Mitteilungen erscheinen im Stream

Wenn du den Bildschirm teilst, wird alles darauf gesendet, auch Mitteilungen. Aktiviere **„Nicht stören“** (oder einen Fokus-Modus), bevor du live gehst.

## Das Wasserzeichen ist nach dem Kauf von Pro noch da

1. Stell sicher, dass du mit demselben **Apple Account** (iPhone/iPad) bzw. **Google-Konto** (Android) angemeldet bist wie beim Kauf.
2. Stell deinen Kauf wieder her:
   - **iPhone und iPad**: Tippe auf das Zahnrad-Symbol (**Einstellungen und Hilfe**) und dann auf **Käufe wiederherstellen**. Du solltest **Dein Kauf wurde wiederhergestellt.** sehen.
   - **Android**: Öffne in der unteren Leiste **Settings** und dann **Purchases → Restore purchases**. Du solltest **Your Pro purchase has been restored.** sehen.
3. Beende die Freigabe und starte sie neu.

Meldet die App, dass kein Kauf gefunden wurde, prüfe das Konto und ob dein Abo noch aktiv ist. Siehe [ScreenShare Pro](/de/ndi-screenshare/pro/).
