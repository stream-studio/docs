---
title: Impostazioni della videocamera
description: Risoluzione, frequenza fotogrammi, esposizione, messa a fuoco, bilanciamento del bianco, obiettivi, stabilizzazione, HDR, effetto specchio e orientamento.
---

La maggior parte delle impostazioni si trova in due posti:

- i **chip dei pannelli** sopra la barra in basso (**Fotocamera**, **Esposizione**, **Zoom**, **Messa a fuoco**…): tocca un chip per aprire il suo pannello, toccalo di nuovo per chiuderlo;
- le **Impostazioni** (il chip con l'ingranaggio): risoluzione, frequenza fotogrammi e opzioni video.

Puoi cambiare tutto anche dalla [pagina di controllo remoto](/it/ndi-camera/remote-control/).

## Risoluzione

**Impostazioni → Risoluzione** (disponibile anche toccando l'indicatore di rete durante la diretta):

| Opzione | Quando usarla |
|---|---|
| **720p · consigliato** (predefinito) | Funziona sulla maggior parte delle reti Wi-Fi. |
| **1080p · Wi-Fi 5 GHz veloce** | Più nitido, richiede un Wi-Fi 5 GHz veloce. |
| **4K · cavo USB-C consigliato** | Il più nitido, ideale con un adattatore Ethernet USB-C. Proposto solo quando l'obiettivo attuale supporta il 4K. |

La risoluzione vale per tutte le uscite (NDI®, browser e RTSP). Le risoluzioni più alte contano soprattutto per NDI, che richiede molta banda. Vedi [Rete](/it/ndi-camera/network/).

:::tip
Se usi la [sorgente Browser di OBS](/it/ndi-camera/obs/), imposta larghezza e altezza corrispondenti: 1280 × 720, 1920 × 1080 o 3840 × 2160.
:::

## Frequenza fotogrammi e sfarfallio

**Impostazioni → Video → Frequenza fotogrammi**: **25**, **30** (predefinito), **50** o **60 fps**.

Le luci alimentate dalla rete elettrica pulsano alla frequenza di rete. Se la frequenza fotogrammi non corrisponde, potresti vedere uno **sfarfallio** o delle bande che scorrono nell'immagine.

| Dove ti trovi | Rete elettrica | Scegli |
|---|---|---|
| Europa, Africa, gran parte dell'Asia, Australia | 50 Hz | **25** o **50 fps** |
| Nord America, parte del Sud America, Giappone (est: 50 Hz, ovest: 60 Hz) | 60 Hz | **30** o **60 fps** |

50 e 60 fps rendono i movimenti più fluidi ma consumano più batteria e banda. Se l'obiettivo attuale non raggiunge la frequenza scelta, l'app mostra **Questa fotocamera è limitata a … fps a questa risoluzione.**

## Esposizione

Tocca il chip **Esposizione**. Tre modalità:

- **Auto**: l'iPhone regola la luminosità da solo. Usa il righello per rendere l'immagine più chiara o più scura (**Luminosità** da −3 a +3 EV).
- **Blocco**: blocca l'esposizione attuale. La luminosità non cambia più quando qualcuno passa davanti alla videocamera. Perfetto per un'inquadratura fissa.
- **Manuale**: imposta gli **ISO** (sensibilità) con il cursore e scegli un tempo di **Otturatore** (da 1/25 a 1/2000 s). Quando passi a Manuale, l'app parte dai valori automatici attuali, così l'immagine non fa salti.

:::tip[Tempo di otturazione e sfarfallio]
Con luci a 50 Hz, usa **1/50** o **1/100**. Con luci a 60 Hz, usa **1/60** o **1/120**. Alza gli ISO se l'immagine è troppo scura, ma ISO più alti significano più rumore.
:::

Vengono proposti solo i tempi di otturazione compatibili con la frequenza fotogrammi: a 50 fps, per esempio, 1/25 non è disponibile.

Esposizione e messa a fuoco tornano su **Auto** ogni volta che apri l'app.

## Messa a fuoco

Tocca il chip **Messa a fuoco**:

- **Auto**: l'iPhone mantiene nitido il soggetto. **Tocca l'immagine** per mettere a fuoco un punto preciso.
- **Blocco**: la messa a fuoco resta alla distanza attuale. Utile quando le persone si muovono davanti a un soggetto fisso (un prodotto, una lavagna).
- **Manuale**: imposta la distanza di messa a fuoco con il righello.

Attiva il **Focus peaking** nel pannello **Aiuti** per vedere cosa è nitido. Vedi [Aiuti per l'immagine](/it/ndi-camera/assists/).

## Bilanciamento del bianco

Il bilanciamento del bianco fa sì che i bianchi appaiano bianchi con qualsiasi luce.

- Di default l'iPhone lo regola **automaticamente**.
- Nella [pagina di controllo remoto](/it/ndi-camera/remote-control/), usa il cursore **White balance** per fissare una temperatura tra 2500 K (luce calda, tungsteno) e 9000 K (ombra, luce fredda), e il pulsante **Auto** per tornare all'automatico.
- Per rendere l'immagine un po' più calda o più fredda, puoi anche usare il cursore **Calore** nel pannello **Look**. Vedi [Look e LUT](/it/ndi-camera/looks-and-luts/).

:::tip
Nelle riprese multicamera, imposta lo stesso bilanciamento del bianco fisso su ogni iPhone, così i colori corrispondono.
:::

## Obiettivi e zoom

- Chip **Fotocamera** → **Obiettivo**: scegli tra gli obiettivi del tuo iPhone (grandangolo, ultra grandangolo, teleobiettivo… a seconda del modello).
- Pulsante **Cambia videocamera** (in basso a destra): videocamera anteriore ↔ posteriore.
- **Zoom**: usa i pulsanti **Zoom -** / **Zoom +**, oppure il chip **Zoom** per un righello preciso.
- Pulsante **Torcia**: accende la luce dell'iPhone (videocamera posteriore).

## Inquadratura centrata

Sugli iPhone con una videocamera anteriore compatibile, il pannello **Fotocamera** mostra **Inquadratura centrata (ti tiene nell'inquadratura)**. Quando è attiva, la videocamera ti segue e ti tiene nell'inquadratura mentre ti muovi.

## Stabilizzazione

**Impostazioni → Video → Stabilizzazione**: **Disattivata** (predefinito), **Standard** o **Cinematografica**.

La stabilizzazione attenua le riprese mosse a mano libera, ma **aggiunge un piccolo ritardo** e ritaglia leggermente l'immagine. Su un treppiede, lasciala **Disattivata**.

## HDR

**Impostazioni → Video → Video HDR** amplia la gamma tra zone scure e chiare, per esempio una persona davanti a una finestra. Disponibile solo con obiettivi e risoluzioni che lo supportano.

## Effetto specchio

**Impostazioni → Video → Specchia la fotocamera frontale nello stream** (attivo di default). Quando è attivo, l'immagine della videocamera anteriore viene inviata come uno specchio, come ti vedi sull'iPhone. Disattivalo se un testo dietro di te (un cartello, il titolo di un libro) deve leggersi correttamente.

## Orientamento

**Impostazioni → Video → Orientamento**:

- **Automatico**: lo stream segue l'orientamento dell'iPhone al momento dell'avvio della diretta.
- **Sempre orizzontale** o **Sempre verticale**: l'app resta in quell'orientamento.

Una volta avviata la diretta, l'orientamento è **bloccato**: lo stream non si gira se inclini l'iPhone o lo appoggi in piano. Per cambiarlo, interrompi la diretta, ruota l'iPhone e riavviala.

## Nome della videocamera

**Impostazioni → Nome dispositivo** è il nome mostrato in OBS, vMix, Zoom e negli strumenti NDI. Dai a ogni iPhone un nome diverso per il multicamera. Vedi [Multicamera](/it/ndi-camera/multicam/).
