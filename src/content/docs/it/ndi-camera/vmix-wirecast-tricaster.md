---
title: vMix, Wirecast, TriCaster
description: Aggiungi il tuo iPhone come ingresso NDI® in vMix, Wirecast o TriCaster.
---

vMix, Wirecast e TriCaster supportano NDI® nativamente: non c'è **niente da installare**. Il tuo iPhone appare come sorgente NDI sulla rete.

## Prima di iniziare

- L'iPhone e il computer sono sulla **stessa rete**. NDI richiede una connessione veloce: Wi-Fi a 5 GHz o un adattatore Ethernet USB-C. Vedi [Rete](/it/ndi-camera/network/).
- Stream Studio NDI Camera è aperta sull'iPhone.

## Passaggi

1. Sull'iPhone, tocca **In diretta**. Il badge mostra **LIVE** e il nome della tua videocamera, per esempio « Stream Studio Cam A1B ».
2. Nel tuo software, aggiungi un ingresso NDI:
   - **vMix**: **Add Input → NDI**, poi seleziona « Stream Studio Cam A1B ».
   - **Wirecast**: aggiungi un nuovo shot e scegli il tuo iPhone tra le sorgenti NDI.
   - **TriCaster**: nella configurazione di un ingresso, scegli il tuo iPhone tra le sorgenti NDI della rete.
3. L'immagine appare. Sull'iPhone, il badge mostra **1 connessi**.

:::note[Screenshot]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
Screenshot in arrivo.
:::

## Luce tally

Quando il tuo software invia le informazioni di tally, l'iPhone le mostra:

- **Bordo rosso** e **In onda** nel badge: la tua videocamera è in onda sull'uscita di programma.
- **Bordo verde**: la tua videocamera è in anteprima, pronta a partire.

Così chi è davanti alla videocamera sa quando è in onda. Vedi [Multicamera](/it/ndi-camera/multicam/).

## Consigli

- Rinomina la videocamera in **Impostazioni → Nome dispositivo** (per esempio "Cam 1 – Conduttore"). Il tuo software mostrerà il nuovo nome.
- Se l'immagine si blocca o scatta, abbassa la risoluzione a **720p** o usa un cavo. L'app mostra un banner rosso **Rete satura** quando la rete non regge.
- L'immagine segue l'orientamento dell'iPhone al momento dell'avvio della diretta. Per inviare sempre in orizzontale, imposta **Impostazioni → Video → Orientamento → Sempre orizzontale**.

:::tip[Niente NDI? Usa il link per browser]
vMix può anche mostrare una pagina web come ingresso (**Web Browser**). Usa il link `http://IP:8080` dell'app, proprio come per la [sorgente Browser di OBS](/it/ndi-camera/obs/). Perdi la luce tally ma ti serve molta meno banda.
:::

Se il tuo iPhone non compare nell'elenco, vedi [Videocamera non trovata](/it/ndi-camera/troubleshooting/#videocamera-non-trovata-in-obs-vmix-o-zoom).
