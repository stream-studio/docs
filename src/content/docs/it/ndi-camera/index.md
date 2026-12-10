---
title: Stream Studio NDI Camera
description: Trasforma il tuo iPhone in una videocamera live per OBS, vMix, Zoom e altro, tramite NDI®, un link per browser o RTSP.
sidebar:
  label: Panoramica
---

**Stream Studio NDI Camera** trasforma il tuo iPhone in una videocamera live wireless. Il computer riceve l'immagine tramite la rete locale, senza cavi e senza scheda di acquisizione. Usala in OBS Studio, vMix, Wirecast, TriCaster, Zoom, Teams, Meet, VLC o semplicemente in un browser web.

:::note[Screenshot]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
Screenshot in arrivo.
:::

## Tre modi per ricevere l'immagine

L'app invia l'immagine in tre modi **contemporaneamente**. Scegli quello più adatto al tuo software.

| | Link per browser (WebRTC) | NDI® | RTSP |
|---|---|---|---|
| **Indirizzo** | `http://IP:8080` | Mostrato per nome, es. « Stream Studio Cam A1B » | `rtsp://IP:8554/preview` |
| **Da installare sul computer** | Niente | Integrato in vMix, Wirecast, TriCaster. OBS richiede il plugin DistroAV + NDI Runtime. Zoom/Teams/Meet richiedono gli NDI Tools. | Niente (VLC o il tuo encoder) |
| **Ritardo (latenza)** | Basso | Il più basso | Più alto (dipende dal lettore) |
| **Luce tally** | No | Sì (bordo rosso / verde) | No |
| **Rete necessaria** | Pochi Mbit/s | Circa 45 Mbit/s (720p), 100 Mbit/s (1080p), 400 Mbit/s (4K) per ricevitore | Pochi Mbit/s |
| **Ideale per** | OBS, qualsiasi browser, configurazioni rapide | Produzioni multicamera, vMix, TriCaster | VLC, encoder hardware, registratori |

:::tip[Non sei sicuro? Inizia con il link per browser]
Funziona ovunque senza installare nulla e richiede poca banda. Puoi passare a NDI in seguito.
:::

## Cosa ti serve

- Un iPhone con **Stream Studio NDI Camera** installata.
- Un computer (o tablet, o TV box) sulla **stessa rete** dell'iPhone:
  - la stessa rete Wi-Fi (meglio a 5 GHz), **oppure**
  - un **adattatore Ethernet USB-C** collegato all'iPhone e un cavo verso il router. È l'opzione più affidabile.
- Quando l'app lo chiede, consenti **Fotocamera**, **Rete locale** e (facoltativamente) **Microfono**. Senza il permesso per la rete locale, il computer non può trovare l'iPhone.

## Avvio rapido in 2 minuti

1. Apri l'app. La prima volta, scegli **dove vuoi vedere il tuo iPhone** (OBS Studio; vMix, Wirecast, TriCaster; Zoom, Teams, Meet; oppure VLC o un altro lettore RTSP) e accetta i permessi.
2. Collega iPhone e computer alla stessa rete Wi-Fi.
3. Tocca il grande pulsante **In diretta** in basso sullo schermo. Il badge in alto mostra **LIVE** e il nome della tua videocamera.
4. Compare una scheda **Collega il tuo software** con i passaggi esatti e il link per il software che hai scelto. Seguila:
   - **OBS**: aggiungi una sorgente Browser con il link `http://IP:8080`. Vedi [OBS Studio](/it/ndi-camera/obs/).
   - **vMix, Wirecast, TriCaster**: aggiungi un ingresso NDI. Vedi [vMix, Wirecast, TriCaster](/it/ndi-camera/vmix-wirecast-tricaster/).
   - **Zoom, Teams, Meet**: usa NDI Webcam. Vedi [Zoom, Teams, Meet](/it/ndi-camera/zoom-teams-meet/).
   - **VLC**: apri il link RTSP. Vedi [RTSP e VLC](/it/ndi-camera/rtsp-vlc/).
5. Appena il tuo software si collega, il badge mostra **1 connessi**. Sei in diretta!

:::tip
Tocca l'icona di condivisione accanto a un link per inviarlo al computer (AirDrop, Messaggi, e-mail…). È più veloce che digitare un indirizzo IP.
:::

## Ritrova i tuoi link in seguito

I link sono sempre in **Impostazioni → Pagine del browser**:

- **Anteprima OBS / browser**: `http://IP:8080`
- **Controllo remoto**: `http://IP:8080/control`

`IP` è l'indirizzo del tuo iPhone sulla rete locale, per esempio `192.168.1.42`. L'app lo inserisce per te.

## La schermata principale in breve

- **In alto a sinistra**: lo stato. **Pronto · « nome »** prima della diretta; **LIVE · nome**, il numero di ricevitori e l'indicatore di rete durante la diretta.
- **In alto a destra**: il pulsante **?** apre questo aiuto.
- **Barra in basso**: disattiva microfono, griglia, torcia · pulsante **In diretta** · zoom −, zoom +, cambia videocamera.
- **Chip dei pannelli** sopra: **Fotocamera**, **Audio**, **Esposizione**, **Zoom**, **Messa a fuoco**, **Look**, **Aiuti**, **Gobbo** e **Impostazioni**.

## Prossimi passi

- [Impostazioni della videocamera](/it/ndi-camera/camera-settings/): risoluzione, frequenza fotogrammi, esposizione, messa a fuoco.
- [Controllo remoto](/it/ndi-camera/remote-control/): controlla l'iPhone da un tablet o da un altro telefono.
- [Rete](/it/ndi-camera/network/): per un'immagine fluida senza fotogrammi persi.
- [Risoluzione dei problemi](/it/ndi-camera/troubleshooting/): videocamera non trovata, immagine nera, sfarfallio…
