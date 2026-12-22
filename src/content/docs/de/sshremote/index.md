---
title: SSH & Telnet Remote
description: "Support für SSH & Telnet Remote auf iPhone, iPad und Mac – was die App kann, Gratis oder Pro, Käufe wiederherstellen und FAQ."
---

**SSH & Telnet Remote** ist ein SSH- und Telnet-Client für iPhone, iPad und Mac, herausgegeben von Stream Studio.

## Was die App kann

- Per **SSH** mit Ihren Servern verbinden – mit Passwort, Schlüssel (ed25519, ECDSA, RSA, Secure Enclave, passphrasegeschützte Schlüssel) oder Zwei-Faktor-Abfragen (keyboard-interactive).
- Host-Schlüssel der Server prüfen und warnen, wenn sich ein Schlüssel ändert.
- Ältere Geräte per **Telnet** erreichen.
- Mit Tabs und geteilter Ansicht, einer zusätzlichen Tastenleiste, Snippets und Port-Weiterleitung in mehreren Sitzungen gleichzeitig arbeiten.
- Dateien per **SFTP** durchsuchen und übertragen.
- Die App mit Face ID oder Touch ID sperren und auf Wunsch Hosts und Snippets mit iCloud synchronisieren.

:::caution[Telnet ist nicht verschlüsselt]
Telnet überträgt alles, auch Passwörter, im Klartext über das Netzwerk. Verwenden Sie es nur in vertrauenswürdigen Netzwerken und bevorzugen Sie SSH, wann immer das Gerät es unterstützt.
:::

## Gratis oder Pro

Die App ist kostenlos zum Herunterladen und Verwenden. Die Gratisversion umfasst:

- bis zu **2 gespeicherte Hosts**;
- **1 erzeugten ed25519-Schlüssel**;
- SSH- und Telnet-Sitzungen mit dem Standardthema.

**Pro** (Abo oder Einmalkauf über den App Store) schaltet frei:

- unbegrenzt viele Hosts;
- vollständige Schlüsselverwaltung: mehrere Schlüssel, Schlüssel importieren, weitere Schlüsseltypen und Secure-Enclave-Schlüssel;
- Port-Weiterleitung, Snippets, Themen, geteilte Ansicht und SFTP.

## Käufe wiederherstellen

Wenn Sie Pro bereits gekauft haben (zum Beispiel auf einem neuen Gerät oder nach einer Neuinstallation), öffnen Sie **Einstellungen › Über › Käufe wiederherstellen** oder tippen Sie auf dem Pro-Bildschirm auf **Wiederherstellen**. Verwenden Sie denselben Apple Account wie beim Kauf.

Um ein Abo zu ändern oder zu kündigen, nutzen Sie die Abo-Einstellungen Ihres Apple Accounts (auf dem iPhone: **Einstellungen › Ihr Name › Abonnements**).

## FAQ

### Werden meine privaten Schlüssel irgendwohin gesendet?

Nein. Private Schlüssel werden auf Ihrem Gerät erzeugt oder importiert und ausschließlich in seinem **Schlüsselbund** (Keychain) gespeichert, optional in der Secure Enclave. Sie werden nie an Stream Studio gesendet und nie synchronisiert, auch nicht mit iCloud.

### Wo werden meine Passwörter gespeichert?

Server-Passwörter werden im **Schlüsselbund** Ihres Geräts gespeichert. Sie werden nie an Stream Studio gesendet und nicht synchronisiert.

### Ist iCloud erforderlich?

Nein. Die iCloud-Synchronisierung ist **optional und standardmäßig ausgeschaltet**. Wenn Sie **Einstellungen › Hosts & Snippets mit iCloud synchronisieren** aktivieren, werden Ihre Hosts und Snippets über Ihren privaten iCloud-Account synchronisiert. Schlüssel und Passwörter bleiben auf jedem Gerät: Auf einem anderen Gerät fragen Hosts, die einen Schlüssel verwenden, nach einem Passwort, bis Sie dort einen Schlüssel hinzufügen.

### Sieht Stream Studio meine Server oder Befehle?

Nein. Verbindungen laufen direkt von Ihrem Gerät zu den Servern, die Sie hinzufügen. Siehe die [Datenschutzerklärung](/de/sshremote/privacy/).

## Kontakt

Fragen, Fehler oder Wünsche: [Kontakt](https://stream.studio/contact-us/).
