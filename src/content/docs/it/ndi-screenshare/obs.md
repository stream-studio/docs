---
title: OBS Studio
description: Aggiungi lo schermo, la fotocamera, le foto o un PDF del tuo telefono a OBS Studio come sorgente NDI® con il plugin gratuito DistroAV, oppure con il Web Viewer su Android.
---

OBS Studio non riceve NDI® da solo: gli servono il plugin gratuito **DistroAV** (in precedenza *obs-ndi*) e l'**NDI Runtime**. Li installi una sola volta, poi il tuo telefono appare in OBS come qualsiasi altra sorgente.

```text
Phone (ScreenShare)  ──Wi-Fi──▶  Router  ──Wi-Fi or cable──▶  Computer (OBS + DistroAV)
```

Su Android puoi anche fare a meno di NDI e usare il link del [Web Viewer](/it/ndi-screenshare/web-viewer/) in una sorgente Browser (vedi sotto).

## 1. Installa DistroAV e l'NDI Runtime

1. Segui la [guida di installazione di DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) per il tuo sistema (Windows, macOS o Linux). Installa il plugin e ti spiega come ottenere l'**NDI Runtime**.
2. Riavvia OBS.
3. Verifica: quando clicchi su **+** sotto **Fonti**, l'elenco ora contiene **NDI™ Source**.

:::caution[Firewall di Windows]
La prima volta che OBS riceve NDI, Windows può chiedere se consentirgli l'accesso alla rete. Consentilo sulle **reti private** e assicurati che la tua Wi-Fi sia impostata come rete **Privata**, non Pubblica.
:::

## 2. Avvia la condivisione sul telefono

- **iPhone e iPad**: scegli una sorgente (per esempio **Schermo**) e tocca **Avvia**, poi **Avvia trasmissione** nel menu di iOS. Per Fotocamera, Foto e PDF, tocca **Avvia fotocamera**, **Avvia foto** o **Avvia PDF**.
- **Android**: scegli una sorgente nella barra in basso e tocca **Start Streaming**.

Il telefono e il computer devono essere sulla **stessa rete Wi-Fi**.

## 3. Aggiungi la sorgente NDI in OBS

1. Sotto **Fonti**, clicca su **+** e scegli **NDI™ Source**. Dagli un nome (per esempio "Telefono") e clicca su **OK**.
2. In **Source name**, seleziona il tuo telefono:
   - iPhone e iPad: « TUO-DISPOSITIVO (Screenshare) »
   - Android: « TUO-DISPOSITIVO (Android Screen) »
3. Clicca su **OK**. L'immagine appare e l'app mostra **1** in **Ricevitori NDI** (**NDI receivers** su Android).

L'audio (audio delle tue app, microfono) arriva insieme alla sorgente NDI. Controlla che la sorgente non sia silenziata nel **Mixer audio** di OBS.

:::tip[Aggiungi la sorgente una volta sola]
Lascia la sorgente NDI nella tua scena. OBS non mostra nulla finché il telefono non condivide, e l'immagine torna appena riparti, qualunque sia la sorgente (Schermo, Fotocamera, Foto o PDF).
:::

:::tip[Adatta l'immagine]
Clicca con il tasto destro sulla sorgente, poi **Trasforma → Adatta allo schermo**. Lo schermo di un telefono condiviso in verticale è stretto: posizionalo su un lato della scena, oppure condividi in **Landscape** (orizzontale) su Android.
:::

## Niente NDI? Il Web Viewer (Android)

Su Android, l'app fornisce anche un link privato del **Web Viewer**, per esempio `http://192.168.1.42:8080/?k=…`. In OBS:

1. Sotto **Fonti**, clicca su **+** e scegli **Browser**.
2. In **URL**, incolla il link completo copiato dall'app (con la parte finale `?k=…`).
3. Imposta **Larghezza** 1920 e **Altezza** 1080 (oppure 1080 × 1920 per uno stream verticale).
4. Spunta **Controlla l'audio tramite OBS** per avere l'audio in OBS.

Vedi [Web Viewer](/it/ndi-screenshare/web-viewer/) per i dettagli. Il Web Viewer non esiste su iPhone e iPad.

## La sorgente non compare nell'elenco?

- La condivisione è avviata sul telefono?
- Stessa rete Wi-Fi, senza isolamento dei client (reti ospiti)?
- Firewall: OBS è consentito sulle reti private?
- Su iPhone e iPad: la **Rete locale** è consentita per ScreenShare nelle **Impostazioni** di iOS?

Elenco completo dei controlli: [Risoluzione dei problemi](/it/ndi-screenshare/troubleshooting/).
