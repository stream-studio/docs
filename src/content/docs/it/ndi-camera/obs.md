---
title: OBS Studio
description: Mostra il tuo iPhone in OBS Studio con una sorgente Browser (consigliata, niente da installare) o con NDI®.
---

Ci sono due modi per portare il tuo iPhone in OBS Studio. Ti consigliamo la **sorgente Browser**: non c'è niente da installare e funziona su qualsiasi rete. Se ti serve il ritardo più basso o una luce tally, usa invece [NDI®](#preferisci-ndi).

## Consigliato: sorgente Browser

### Prima di iniziare

- L'iPhone e il computer sono sulla **stessa rete Wi-Fi** (oppure l'iPhone usa un adattatore Ethernet USB-C).
- Stream Studio NDI Camera è **aperta** sull'iPhone.

### Passaggi

1. Sull'iPhone, tocca **In diretta**. La scheda **Collega il tuo software** mostra il tuo link, per esempio `http://192.168.1.42:8080`.
   Lo trovi anche in qualsiasi momento in **Impostazioni → Pagine del browser → Anteprima OBS / browser**.
2. In OBS, sotto **Fonti**, clicca su **+** e scegli **Browser**. Dagli un nome (per esempio "iPhone") e clicca su **OK**.
3. In **URL**, incolla il link dell'app.
4. Imposta **Larghezza** e **Altezza** in base alla risoluzione scelta nell'app:

   | Risoluzione nell'app | Larghezza | Altezza |
   |---|---|---|
   | 720p (predefinita) | 1280 | 720 |
   | 1080p | 1920 | 1080 |
   | 4K | 3840 | 2160 |

   La scheda dell'app mostra i valori esatti per la risoluzione attuale. Se riprendi in **verticale**, inverti larghezza e altezza (per esempio 720 × 1280).
5. Spunta **Controlla l'audio tramite OBS** per avere l'audio dell'iPhone in OBS.
6. Clicca su **OK**. L'immagine appare.

:::note[Screenshot]
<!-- SCREENSHOT: OBS Browser source properties with URL http://IP:8080, width 1280, height 720 and "Control audio via OBS" ticked -->
Screenshot in arrivo.
:::

:::tip[L'immagine appare da sola]
Puoi aggiungere la sorgente Browser **prima** di avviare la diretta. OBS mostra nero finché non tocchi **In diretta**, poi l'immagine appare automaticamente. Se interrompi e riavvii la diretta, torna da sola. Non serve aggiornare.
:::

All'interno di OBS, la pagina non mostra **nessun testo** sopra la tua immagine (nessun messaggio "Connecting…"): vedi solo nero durante l'attesa, poi la tua videocamera.

:::tip[Invia il link al computer]
Accanto al link nell'app, tocca l'icona per copiare, oppure l'icona di condivisione per inviarlo tramite AirDrop, Messaggi o e-mail.
:::

### Buono a sapersi

- Il link resta lo stesso finché il tuo iPhone mantiene lo stesso indirizzo sulla rete. Se l'indirizzo cambia (nuovo Wi-Fi, riavvio del router), aggiorna l'URL nelle proprietà della sorgente.
- Tieni l'app **aperta e in primo piano** sull'iPhone.
- Se manca l'audio, controlla che **Controlla l'audio tramite OBS** sia spuntato e che la sorgente non sia silenziata nel **Mixer audio**. Vedi [Audio](/it/ndi-camera/audio/).

## Preferisci NDI®?

NDI è uno standard professionale per il video su rete. In OBS richiede un po' più di configurazione.

**Vantaggi**

- Il **ritardo più basso**.
- La **luce tally**: un bordo rosso sull'iPhone quando la tua videocamera è in onda, verde quando è in anteprima. Comoda per il multicamera.
- Ideale per le configurazioni [multicamera](/it/ndi-camera/multicam/).

**Svantaggi**

- Due installazioni gratuite sul computer: il plugin **DistroAV** e l'**NDI Runtime**.
- Una **rete veloce**: circa 45 Mbit/s in 720p, 100 Mbit/s in 1080p e 400 Mbit/s in 4K. Usa il Wi-Fi a 5 GHz o, meglio ancora, un cavo. Vedi [Rete](/it/ndi-camera/network/).

### Passaggi

1. Sul computer, installa il plugin **DistroAV** per OBS e l'**NDI Runtime** seguendo la [guida di installazione di DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation). Riavvia OBS.
   Nell'app, la sezione **Preferisci NDI®?** della scheda di aiuto ha un pulsante **Invia il link di installazione di DistroAV al mio computer**.
2. Sull'iPhone, tocca **In diretta**.
3. In OBS, sotto **Fonti**, clicca su **+** e scegli **NDI™ Source**.
4. In **Source name**, seleziona il tuo iPhone, per esempio « Stream Studio Cam A1B ». Clicca su **OK**.

:::note[Screenshot]
<!-- SCREENSHOT: OBS NDI Source properties with the iPhone selected in "Source name" -->
Screenshot in arrivo.
:::

:::tip
Il nome mostrato in OBS è il **Nome dispositivo** nelle **Impostazioni**. Dagli un nome chiaro come "iPhone – Campo largo", soprattutto se usi più iPhone.
:::

Se l'iPhone non compare nell'elenco, vedi [Videocamera non trovata](/it/ndi-camera/troubleshooting/#videocamera-non-trovata-in-obs-vmix-o-zoom).
