---
title: Multicamera
description: Usa più iPhone contemporaneamente, con nomi univoci e la luce tally.
---

Usa più iPhone come configurazione multicamera: un campo largo, un primo piano, una vista dall'alto… Ogni iPhone esegue Stream Studio NDI Camera e appare come sorgente separata.

## 1. Dai a ogni iPhone un nome univoco

Apri **Impostazioni → Nome dispositivo** su ogni iPhone e dagli un nome chiaro e diverso, per esempio:

- `Cam 1 – Campo largo`
- `Cam 2 – Conduttore`
- `Cam 3 – Tavolo`

È il nome mostrato in OBS, vMix, Zoom e negli strumenti NDI®. Le nuove installazioni ricevono già un nome univoco (« Stream Studio Cam » seguito da 3 caratteri), ma un nome chiaro fa risparmiare tempo sul set.

## 2. Scegli come collegarti

| | NDI | Link per browser |
|---|---|---|
| **Trovare le videocamere** | Per nome, nell'elenco NDI del tuo software | Un link per iPhone (ognuno ha il proprio indirizzo IP) |
| **Luce tally** | Sì | No |
| **Rete** | Pesante: circa 45 / 100 / 400 Mbit/s per videocamera in 720p / 1080p / 4K | Leggera: pochi Mbit/s per videocamera |
| **Ideale per** | vMix, TriCaster, OBS con DistroAV, su una rete cablata o un Wi-Fi 5 GHz potente | OBS su un Wi-Fi normale |

:::caution[Somma la banda]
Con NDI, tre iPhone in 1080p richiedono circa 300 Mbit/s sulla stessa rete. Usa il 720p, il Wi-Fi a 5 GHz o degli [adattatori Ethernet USB-C](/it/ndi-camera/network/#lopzione-più-affidabile-un-adattatore-ethernet-usb-c).
:::

## 3. Usa la luce tally

Con NDI, quando il tuo software invia il tally:

- un **bordo rosso** sull'iPhone (e **In onda** nel badge) significa che questa videocamera è **in onda sull'uscita di programma**;
- un **bordo verde** significa che è in **anteprima**, pronta per essere mandata in onda.

Chi è davanti alla videocamera sa così quale iPhone guardare. La [pagina di controllo remoto](/it/ndi-camera/remote-control/) mostra lo stesso stato (**ON AIR** / **PREVIEW**).

## Consigli

- Imposta la **stessa frequenza fotogrammi** su ogni iPhone (25/50 fps nei paesi a 50 Hz, 30/60 fps nei paesi a 60 Hz).
- Uniforma i colori: bilanciamento del bianco fisso, esposizione bloccata e lo stesso look. Vedi [Look e LUT](/it/ndi-camera/looks-and-luts/#uniformare-più-videocamere).
- Apri una scheda del [controllo remoto](/it/ndi-camera/remote-control/) per ogni iPhone su un computer o un tablet, per regolare tutte le videocamere da un unico posto.
- Collega ogni iPhone all'alimentazione per le sessioni lunghe.
