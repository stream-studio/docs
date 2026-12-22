---
title: SSH & Telnet Remote
description: "Assistenza per SSH & Telnet Remote su iPhone, iPad e Mac: cosa fa l'app, gratis o Pro, ripristino acquisti e FAQ."
---

**SSH & Telnet Remote** è un client SSH e Telnet per iPhone, iPad e Mac, pubblicato da Stream Studio.

## Cosa fa l'app

- Collegarti ai tuoi server via **SSH** con password, chiave (ed25519, ECDSA, RSA, Secure Enclave, chiavi protette da passphrase) o autenticazione a due fattori (keyboard-interactive).
- Verificare le chiavi host dei server e avvisarti se una chiave cambia.
- Collegarti a dispositivi più vecchi via **Telnet**.
- Lavorare su più sessioni contemporaneamente con schede e vista divisa, una riga di tasti extra, snippet e inoltro delle porte.
- Sfogliare e trasferire file via **SFTP**.
- Bloccare l'app con Face ID o Touch ID e, se vuoi, sincronizzare host e snippet con iCloud.

:::caution[Telnet non è cifrato]
Telnet invia tutto, password comprese, in chiaro sulla rete. Usalo solo su reti affidabili e preferisci SSH quando il dispositivo lo supporta.
:::

## Gratis o Pro

L'app è gratuita da scaricare e usare. La versione gratuita include:

- fino a **2 host salvati**;
- **1 chiave ed25519 generata**;
- sessioni SSH e Telnet con il tema predefinito.

**Pro** (abbonamento o acquisto una tantum, tramite App Store) sblocca:

- host illimitati;
- gestione completa delle chiavi: più chiavi, importazione di chiavi, altri tipi di chiave e chiavi Secure Enclave;
- inoltro delle porte, snippet, temi, vista divisa e SFTP.

## Ripristinare gli acquisti

Se hai già acquistato Pro (ad esempio su un nuovo dispositivo o dopo una reinstallazione), apri **Impostazioni › Info › Ripristina acquisti**, oppure tocca **Ripristina** nella schermata Pro. Usa lo stesso account Apple con cui hai acquistato.

Per modificare o annullare un abbonamento, usa gli abbonamenti del tuo account Apple (su iPhone: **Impostazioni › il tuo nome › Abbonamenti**).

## FAQ

### Le mie chiavi private vengono inviate da qualche parte?

No. Le chiavi private vengono create o importate sul dispositivo e salvate solo nel suo **portachiavi** (Keychain), facoltativamente nella Secure Enclave. Non vengono mai inviate a Stream Studio e non vengono mai sincronizzate, nemmeno con iCloud.

### Dove vengono salvate le mie password?

Le password dei server vengono salvate nel **portachiavi** del dispositivo. Non vengono mai inviate a Stream Studio e non vengono sincronizzate.

### iCloud è obbligatorio?

No. La sincronizzazione iCloud è **facoltativa e disattivata per impostazione predefinita**. Se attivi **Impostazioni › Sincronizza host e snippet con iCloud**, host e snippet vengono sincronizzati tramite il tuo account iCloud privato. Chiavi e password restano su ciascun dispositivo: su un altro dispositivo, gli host che usano una chiave chiedono una password finché non vi aggiungi una chiave.

### Stream Studio vede i miei server o i miei comandi?

No. Le connessioni vanno direttamente dal tuo dispositivo ai server che aggiungi. Vedi l'[informativa sulla privacy](/it/sshremote/privacy/).

## Contatti

Domande, bug o suggerimenti: [contattaci](https://stream.studio/contact-us/).
