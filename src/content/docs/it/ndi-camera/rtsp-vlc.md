---
title: RTSP e VLC
description: Guarda o registra il tuo iPhone con VLC, ffplay o un encoder hardware usando il link RTSP.
---

RTSP è un link video standard riconosciuto da molti lettori, encoder e registratori. Stream Studio NDI Camera lo fornisce in aggiunta a NDI® e al link per browser, **senza installare nulla**.

## Il tuo link RTSP

```
rtsp://IP:8554/preview
```

`IP` è l'indirizzo del tuo iPhone, per esempio `rtsp://192.168.1.42:8554/preview`. Quando la diretta è attiva e nessun ricevitore è ancora collegato, la scheda **Collega il tuo software** mostra il link completo (se al primo avvio dell'app hai scelto "VLC o un altro lettore RTSP", viene mostrato in grande e puoi selezionarlo per copiarlo).

:::note
Il link RTSP funziona **solo mentre la diretta è attiva**. Tocca prima **In diretta**.
:::

## Aprilo in VLC

1. Sull'iPhone, tocca **In diretta**.
2. In VLC, scegli **Media → Apri flusso di rete** (su Mac: **File → Open Network**).
3. Incolla il link RTSP e clicca su **Riproduci**.

:::note[Screenshot]
<!-- SCREENSHOT: VLC "Open Network Stream" dialog with rtsp://IP:8554/preview -->
Screenshot in arrivo.
:::

## Aprilo con ffplay

Se hai FFmpeg installato:

```sh
ffplay rtsp://192.168.1.42:8554/preview
```

Per un ritardo più basso, puoi ridurre il buffering:

```sh
ffplay -fflags nobuffer -flags low_delay rtsp://192.168.1.42:8554/preview
```

## Encoder, registratori e altri software

La maggior parte degli encoder hardware, registratori, videowall e software NVR/videosorveglianza accetta un URL RTSP come sorgente. Incolla lo stesso link nel loro ingresso "RTSP", "telecamera IP" o "flusso di rete".

## Consigli

- RTSP usa poca banda (video H.264 compresso, pochi Mbit/s), quindi funziona bene su un Wi-Fi normale.
- I lettori fanno buffering di RTSP, quindi il ritardo è più alto che con NDI o il link per browser. Usa NDI o il browser se ti serve una latenza bassa.
- Se il lettore mostra un errore subito dopo l'avvio della diretta, aspetta qualche secondo e riprova. Vedi [RTSP non parte](/it/ndi-camera/troubleshooting/#rtsp-errore-503-o-avvio-lento).
- La risoluzione segue l'impostazione dell'app (720p di default). Vedi [Impostazioni della videocamera](/it/ndi-camera/camera-settings/#risoluzione).
