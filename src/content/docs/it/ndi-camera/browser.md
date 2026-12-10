---
title: Guarda in un browser
description: Guarda la videocamera del tuo iPhone in qualsiasi browser sulla stessa rete e condividi il link.
---

Qualsiasi dispositivo sulla stessa rete può guardare il tuo iPhone in un browser web: un computer, un tablet, un altro telefono, una smart TV. Nessuna app, nessun plugin. Funziona anche senza NDI®.

## Apri la pagina

1. Sull'iPhone, tocca **In diretta**.
2. Sull'altro dispositivo, apri un browser (Chrome, Safari, Edge, Firefox…) e vai al link mostrato nell'app, per esempio:

   ```
   http://192.168.1.42:8080
   ```

   Lo trovi nella scheda **Collega il tuo software** durante la diretta e in qualsiasi momento in **Impostazioni → Pagine del browser → Anteprima OBS / browser**.
3. L'immagine appare a schermo intero.

:::note[Screenshot]
<!-- SCREENSHOT: the browser page showing the iPhone camera full screen -->
Screenshot in arrivo.
:::

## Cosa puoi vedere sulla pagina

I messaggi della pagina sono in inglese:

| Messaggio | Significato |
|---|---|
| **Connecting…** | La pagina sta cercando l'iPhone. |
| **Waiting for the live to start…** | L'iPhone è stato trovato ma la diretta non è ancora partita. L'immagine appare da sola quando tocchi **In diretta**. |
| **Camera offline · reconnecting…** | La pagina non riesce a raggiungere l'iPhone (app chiusa, rete diversa…). Continua a riprovare. |
| Pulsante **▶ Play** | Il browser ha bloccato la riproduzione automatica con audio. Clicca su **Play**. |

Puoi aprire la pagina **prima** di avviare la diretta: aspetta e si collega automaticamente.

## Condividi il link

- In **Impostazioni → Pagine del browser**, tocca l'icona di condivisione accanto ad **Anteprima OBS / browser** per inviare il link tramite AirDrop, Messaggi, e-mail…
- Il link funziona solo per i dispositivi sulla **stessa rete locale** dell'iPhone. Non è un link Internet pubblico.
- Più browser possono guardare contemporaneamente. Ogni spettatore usa un po' di banda in upload sull'iPhone, quindi limitati a pochi.

:::tip[Controlla la ricezione]
Durante la diretta, tocca l'indicatore di rete in alto sullo schermo. La sezione **Spettatori browser (WebRTC)** mostra il numero di spettatori, la latenza, la perdita di pacchetti e il jitter.
:::

## Nascondi il testo per una visualizzazione pulita

In OBS la pagina non mostra mai testo. In un altro browser (per esempio per mostrare la videocamera su una TV o un videowall), aggiungi `?clean` al link per nascondere i messaggi di stato:

```
http://192.168.1.42:8080/?clean
```

## Vedi anche

- Mostra la pagina in OBS: [OBS Studio](/it/ndi-camera/obs/).
- Controlla la videocamera da un browser: [Controllo remoto](/it/ndi-camera/remote-control/).
