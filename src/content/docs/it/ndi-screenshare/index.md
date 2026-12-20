---
title: NDI ScreenShare
description: Invia lo schermo, la fotocamera, le foto o un PDF del tuo telefono a OBS, vMix o Wirecast come sorgente NDI® tramite Wi-Fi. Niente cavi, niente scheda di acquisizione.
sidebar:
  label: Panoramica
---

**NDI ScreenShare** (chiamata **ScreenShare** su iPhone e iPad) trasforma il tuo telefono in una sorgente NDI® sulla rete locale. Il computer riceve l'immagine tramite Wi-Fi, senza cavi e senza scheda di acquisizione, in OBS Studio, vMix, Wirecast o in qualsiasi app che riceve NDI.

## Quattro sorgenti, un'unica app

Scegli cosa inviare. Il tuo software di produzione vede sempre la **stessa sorgente NDI**, qualunque cosa condividi.

| Sorgente | Cosa invia | Audio |
|---|---|---|
| **Schermo** | Tutto ciò che è sullo schermo: app, giochi, presentazioni | L'audio delle tue app (e la tua voce su iPhone, se attivi il microfono) |
| **Fotocamera** | Fotocamera anteriore o posteriore, in diretta, in 1080p | Microfono del telefono (facoltativo) |
| **Foto** | Una presentazione di foto dalla tua libreria, in 1080p | Nessuno |
| **PDF** | Le tue slide, pagina per pagina, in 1080p | Nessuno |

I dettagli di ogni sorgente: [Le quattro sorgenti](/it/ndi-screenshare/sources/).

## iPhone/iPad o Android: cosa cambia

| | iPhone e iPad | Android |
|---|---|---|
| **Nome dell'app** | ScreenShare | NDI ScreenShare |
| **Nome della sorgente NDI** | « TUO-DISPOSITIVO (Screenshare) » | « TUO-DISPOSITIVO (Android Screen) » |
| **Avviare la condivisione dello schermo** | Dal menu di trasmissione di iOS (**Avvia trasmissione**) | Pulsante **Start Streaming** (avvia lo streaming), poi la richiesta di acquisizione dello schermo di Android |
| **Condivisione dello schermo in background** | Sì, puoi uscire dall'app | Sì, una notifica indica che sei in diretta |
| **Fotocamera, Foto, PDF** | Tieni l'app aperta | Lo streaming continua in background |
| **Web Viewer (link per browser)** | No | Sì, vedi [Web Viewer](/it/ndi-screenshare/web-viewer/) |

La prima parte del nome della sorgente NDI è il nome di rete del tuo dispositivo, quindi cambia da un telefono all'altro. La parte tra parentesi è sempre la stessa.

## Cosa ti serve

- Un telefono o un tablet con l'app installata: iPhone o iPad con iOS 17.5 o successivo, oppure Android 12 o successivo.
- Un computer sulla **stessa rete** del telefono (stessa Wi-Fi, idealmente a 5 GHz; il computer può anche essere collegato via cavo allo stesso router).
- NDI sul computer:
  - **OBS Studio**: il plugin gratuito **DistroAV** e l'**NDI Runtime**. Vedi [OBS Studio](/it/ndi-screenshare/obs/).
  - **vMix** e **Wirecast**: niente da installare, ricevono NDI già di serie. Vedi [vMix e Wirecast](/it/ndi-screenshare/vmix-wirecast/).
- Quando l'app lo chiede, consenti l'accesso alla **Rete locale** (iPhone/iPad). Senza questo permesso, il computer non riesce a trovare il telefono.

## Avvio rapido

### Su iPhone e iPad

1. Apri **ScreenShare**. La prima volta, l'introduzione chiede l'accesso alla **Rete locale**: tocca **Consenti rete locale**.
2. Collega l'iPhone e il computer alla stessa rete Wi-Fi.
3. Scegli il riquadro **Schermo** e tocca **Avvia**. Si apre il menu di trasmissione di iOS: scegli **ScreenShare**, attiva il microfono se vuoi inviare la tua voce, poi tocca **Avvia trasmissione**.
4. Sul computer, aggiungi una sorgente NDI e scegli « TUO-DISPOSITIVO (Screenshare) ». In OBS: **Fonti → + → NDI™ Source**. Vedi [OBS Studio](/it/ndi-screenshare/obs/).
5. L'app mostra **IN DIRETTA** e il numero di **Ricevitori NDI**. Sei in diretta!

Per interrompere, tocca **Interrompi** nell'app, oppure l'indicatore rosso di registrazione in alto sullo schermo.

### Su Android

1. Apri **NDI ScreenShare** e scegli **Screen** (Schermo) nella barra in basso.
2. Collega il telefono e il computer alla stessa rete Wi-Fi.
3. Scegli **Portrait** (verticale) o **Landscape** (orizzontale), poi tocca **Start Streaming**.
4. La prima volta, l'app spiega **Sound of your apps** (l'audio delle tue app): tocca **Allow** (Consenti) per inviare l'audio delle tue app, oppure **Continue without sound** (continua senza audio). Poi accetta la richiesta di acquisizione dello schermo di Android.
5. Sul computer, aggiungi una sorgente NDI e scegli « TUO-DISPOSITIVO (Android Screen) ». Il tuo software non ha NDI? Usa invece il link del [Web Viewer](/it/ndi-screenshare/web-viewer/).
6. L'app mostra il numero di **NDI receivers** (ricevitori NDI) e di **Web viewers** (spettatori web). Durante la diretta resta visibile una notifica, con un pulsante **Stop**.

:::tip[Attiva Non disturbare]
Quando condividi lo schermo, vengono inviate anche le notifiche che compaiono. Attiva **Non disturbare** prima di andare in diretta.
:::

:::note[Versione gratuita]
L'app è gratuita e tutte le sorgenti funzionano. La versione gratuita aggiunge una filigrana all'immagine; [ScreenShare Pro](/it/ndi-screenshare/pro/) la rimuove.
:::

## Prossimi passi

- [OBS Studio](/it/ndi-screenshare/obs/): installa DistroAV e aggiungi la sorgente NDI.
- [vMix e Wirecast](/it/ndi-screenshare/vmix-wirecast/): aggiungi un input NDI.
- [Web Viewer](/it/ndi-screenshare/web-viewer/) (Android): guarda in qualsiasi browser, o in OBS senza NDI.
- [Risoluzione dei problemi](/it/ndi-screenshare/troubleshooting/): sorgente non visibile, ritardo, niente audio, filigrana.

---

NDI® è un marchio registrato di Vizrt NDI AB.
