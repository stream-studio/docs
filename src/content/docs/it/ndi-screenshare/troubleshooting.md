---
title: Risoluzione dei problemi
description: Sorgente NDI® non visibile in OBS o vMix, ritardo e qualità dell'immagine, niente audio, immagine nera, filigrana ancora presente dopo l'acquisto di Pro.
---

## La sorgente NDI non compare

Il tuo telefono non è nell'elenco delle sorgenti NDI® di OBS, vMix o Wirecast. Controlla questi punti nell'ordine.

1. **La condivisione è avviata?** La sorgente esiste solo mentre l'app trasmette: l'app mostra **IN DIRETTA** (iPhone/iPad) o il timer dello streaming (Android).
2. **Stessa rete?** Il telefono e il computer devono essere sulla **stessa rete Wi-Fi** e nella stessa sottorete. Non uno sulla Wi-Fi principale e l'altro su una rete ospiti, né il telefono sui dati cellulare. Un computer collegato via cavo allo **stesso router** va benissimo.
3. **Wi-Fi ospiti, rete di hotel, ufficio o scuola?** Queste reti usano spesso l'**isolamento dei client** (o "isolamento AP"): i dispositivi non si vedono tra loro. Usa un'altra rete, un router personale, oppure disattiva l'isolamento nelle impostazioni del router.
4. **Rete locale consentita? (iPhone e iPad)** Apri **Impostazioni → Privacy e sicurezza → Rete locale** di iOS e attiva **ScreenShare**. Senza questo permesso, il computer non vede l'iPhone.
5. **Firewall sul computer?**
   - **Windows**: consenti OBS, vMix o NDI Tools sulle **reti private** quando Windows lo chiede, e imposta la connessione Wi-Fi o Ethernet come rete **Privata**, non Pubblica. Anche i firewall degli antivirus di terze parti possono bloccare NDI.
   - **Mac**: in **Impostazioni di Sistema → Rete → Firewall**, consenti le connessioni in entrata per OBS. In **Impostazioni di Sistema → Privacy e sicurezza → Rete locale**, consenti OBS.
6. **VPN?** Disattiva qualsiasi VPN sul computer e sul telefono: può nascondere la rete locale.
7. **OBS: DistroAV è installato insieme all'NDI Runtime?** Senza di essi, in OBS non c'è **NDI™ Source**. Vedi [OBS Studio](/it/ndi-screenshare/obs/).
8. **Riavvia**: interrompi e riavvia la condivisione nell'app, e riavvia OBS o vMix.

### Rilevamento bloccato sulla rete (mDNS / Bonjour)

NDI trova le sorgenti automaticamente con **mDNS** (Bonjour), un protocollo multicast. Alcuni router, sistemi mesh o reti gestite bloccano il multicast, quindi la sorgente non compare mai anche se la rete funziona.

- Nelle impostazioni del router, cerca opzioni come **multicast**, **IGMP snooping** o **mDNS / Bonjour** e abilitale.
- **Aggiungi a mano l'indirizzo IP del telefono.** Trova l'indirizzo IP del telefono (Android: è all'inizio del link del Web Viewer; iPhone: **Impostazioni → Wi-Fi → ⓘ** accanto alla tua rete). Poi:
  - con **NDI Access Manager** (incluso negli NDI Tools gratuiti), apri **Remote Sources** e aggiungi l'indirizzo IP del telefono;
  - in OBS con DistroAV, aggiungi l'indirizzo IP nell'impostazione **extra IPs** del plugin (impostazioni di DistroAV nel menu **Strumenti**), poi riavvia OBS.
- **Android, test rapido**: apri il link del [Web Viewer](/it/ndi-screenshare/web-viewer/) sul computer. Se l'immagine appare, la rete è a posto e il problema riguarda il rilevamento NDI o il firewall.

## Ritardo, scatti o qualità scarsa

NDI invia video di alta qualità e richiede una rete veloce e stabile.

- Usa la **Wi-Fi a 5 GHz** (o Wi-Fi 6), vicino al router. Evita le reti a 2,4 GHz affollate.
- **Collega il computer al router** con un cavo: così solo il telefono usa la Wi-Fi.
- Evita altro traffico pesante nello stesso momento (download, backup nel cloud, videochiamate sulla stessa Wi-Fi).
- Tieni il telefono **in carica** e non troppo caldo: un telefono caldo riduce le prestazioni.
- **Foto** e **PDF** inviano un'immagine fissa in 1080p: richiedono molta meno banda dello schermo o della fotocamera.
- Su Android, il [Web Viewer](/it/ndi-screenshare/web-viewer/) è più leggero di NDI su una rete debole.
- Nel software del computer, ridimensiona la sorgente alla sua dimensione reale: allargare a tutto schermo lo schermo verticale di un telefono lo rende sfocato.

## Niente audio

**Schermo su iPhone e iPad**

- L'audio delle tue app viene inviato automaticamente. Per la tua **voce**, attiva il **microfono** nel menu di trasmissione di iOS (tocca **Avvia**, poi il pulsante del microfono) prima di **Avvia trasmissione**.
- Controlla il volume dell'app che condividi e che la modalità silenziosa non la stia silenziando.

**Schermo su Android**

- Android ha bisogno del permesso per il microfono per acquisire l'audio delle tue app. Se hai scelto **Continue without sound**, consenti il microfono per NDI ScreenShare in **Impostazioni → App → NDI ScreenShare → Autorizzazioni** di Android, poi riavvia lo streaming.
- Alcune app non permettono di acquisirne l'audio: restano mute nello stream.

**Fotocamera**

- Controlla che sia selezionato **Audio attivato** (**Sound on** su Android). Se l'app mostra **Attiva audio** o **Niente audio: il microfono non è consentito.**, toccalo oppure consenti il microfono nelle impostazioni del telefono.

**Foto e PDF** non inviano audio.

**Nel tuo software**

- OBS: controlla che la sorgente non sia silenziata nel **Mixer audio**. Con il Web Viewer, spunta **Controlla l'audio tramite OBS** nella sorgente Browser.
- vMix: controlla che l'audio dell'input sia attivo.

## Immagine nera

- **Le app che proteggono i loro video** (la maggior parte dei servizi di streaming) inviano un'immagine nera: è la loro protezione anticopia, non un bug.
- **iPhone e iPad**: se ScreenShare non è stata selezionata nel menu di trasmissione di iOS, non viene inviato nulla. Tocca **Avvia**, scegli **ScreenShare**, poi **Avvia trasmissione**.
- **Android**: alcune app nascondono il loro contenuto all'acquisizione dello schermo (app bancarie, video protetti).

## Le notifiche compaiono nello stream

Quando condividi lo schermo, viene inviato tutto ciò che c'è sopra, notifiche comprese. Attiva **Non disturbare** (o una modalità Full immersion) prima di andare in diretta.

## La filigrana è ancora presente dopo l'acquisto di Pro

1. Assicurati di aver effettuato l'accesso con lo stesso **Account Apple** (iPhone/iPad) o **account Google** (Android) usato per l'acquisto.
2. Ripristina l'acquisto:
   - **iPhone e iPad**: tocca l'icona a forma di ingranaggio (**Impostazioni e aiuto**), poi **Ripristina acquisti**. Dovresti vedere **Il tuo acquisto è stato ripristinato.**
   - **Android**: apri **Settings** (Impostazioni) nella barra in basso, poi **Purchases → Restore purchases**. Dovresti vedere **Your Pro purchase has been restored.**
3. Interrompi e riavvia la condivisione.

Se l'app dice che non è stato trovato alcun acquisto, controlla l'account e che l'abbonamento sia ancora attivo. Vedi [ScreenShare Pro](/it/ndi-screenshare/pro/).
