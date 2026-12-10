---
title: Audio
description: Scegli il microfono, usa gli AirPods o un microfono con filo, disattiva l'audio e ricevi il suono in OBS.
---

Stream Studio NDI Camera può inviare l'audio insieme al video. Il microfono è **facoltativo**: se hai rifiutato l'accesso al microfono, puoi comunque andare in diretta solo con il video.

## Scegli il microfono

1. Tocca il chip **Audio**.
2. Apri il menu **Microphone** e scegli:
   - **Automatico**: iOS sceglie l'ingresso (per esempio i tuoi AirPods appena sono collegati). Il nome del microfono in uso compare sotto.
   - **iPhone · microfono anteriore**, **iPhone · microfono posteriore** o **iPhone · microfono inferiore**: uno dei microfoni integrati dell'iPhone. Usa quello rivolto verso chi parla.
   - **Cuffie con filo**, un microfono o un'interfaccia audio USB-C, oppure i tuoi **AirPods** con il loro nome.
3. Hai collegato un nuovo microfono? Tocca **Refresh** per aggiornare l'elenco.

Se il microfono scelto viene scollegato (AirPods rimessi nella custodia…), l'app torna su **Automatico**.

L'indicatore di livello a destra dello schermo mostra che il suono arriva.

:::note[Screenshot]
<!-- SCREENSHOT: the Audio panel with the Microphone menu open (Automatic, iPhone · front mic, AirPods…) -->
Screenshot in arrivo.
:::

## AirPods e microfoni Bluetooth

Gli AirPods e le altre cuffie Bluetooth funzionano come microfoni wireless, comodi quando chi parla è a qualche metro dall'iPhone.

- Collegali all'iPhone come al solito, poi sceglili nel menu **Microphone** (o lascia **Automatico**).
- I microfoni Bluetooth hanno una qualità audio inferiore rispetto ai microfoni integrati dell'iPhone o a un microfono con filo, e aggiungono un piccolo ritardo. Per il suono migliore, usa un microfono con filo USB-C o Lightning.

## Disattivare l'audio

Tocca il **pulsante del microfono** in basso a sinistra. Quando è rosso e barrato, l'audio è disattivato. Puoi disattivarlo anche dal [controllo remoto](/it/ndi-camera/remote-control/) con il pulsante **Mic**.

## Audio in OBS

- **Sorgente browser**: spunta **Controlla l'audio tramite OBS** nelle proprietà della sorgente. Il suono compare così nel **Mixer audio** di OBS. Senza questa opzione, OBS non cattura l'audio.
- **Sorgente NDI®**: l'audio arriva automaticamente con l'immagine.

:::tip[Audio non sincronizzato?]
Se l'audio è in anticipo o in ritardo rispetto all'immagine, usa le **Proprietà audio avanzate** di OBS (clic destro sulla sorgente nel Mixer audio) e regola **Sync Offset**.
:::

## Audio in altri software

- **vMix, Wirecast, TriCaster**: l'ingresso NDI include l'audio.
- **Zoom, Teams, Meet**: vedi [Zoom, Teams, Meet](/it/ndi-camera/zoom-teams-meet/#audio).
- **Pagina del browser**: se il browser blocca la riproduzione automatica con audio, clicca su **▶ Play**.

Ancora niente audio? Vedi [Risoluzione dei problemi](/it/ndi-camera/troubleshooting/#nessun-audio).
