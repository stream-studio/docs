---
title: Rete
description: L'indicatore di rete, quanta banda serve per ogni modalità, consigli sul Wi-Fi e uso di un adattatore Ethernet USB-C.
---

La tua immagine viaggia sulla rete locale. Una buona rete significa un'immagine fluida; una rete satura significa fotogrammi persi e blocchi.

## L'indicatore di rete

Durante la diretta, accanto al badge **LIVE** compare un **indicatore di rete**. Mostra:

- **come lo stream esce dall'iPhone**: **Wi-Fi**, **Cavo USB-C** o **Hotspot personale**;
- la **velocità di upload** attuale, per esempio **Wi-Fi · 42 Mbit/s**.

Il suo colore ti dice quanto bene la rete regge NDI®:

| Colore | Significato |
|---|---|
| Grigio | Ancora nessun ricevitore NDI: niente da misurare. |
| Verde | **La connessione regge il flusso.** |
| Arancione | **La connessione è al limite: alcune immagini possono saltare.** |
| Rosso | **La connessione è satura: le immagini saltano. Riduci la risoluzione o usa un cavo.** |

Quando la rete è satura, compare un banner rosso: **Rete satura: le immagini saltano. Passa a 720p**. Toccalo per passare al 720p con un tocco.

:::note
L'indicatore misura lo stream NDI. Browser e RTSP usano molta meno banda e saturano raramente la rete.
:::

## Dettagli della rete

Tocca l'indicatore per aprire il pannello **Rete**:

- **Il flusso passa da**: Wi-Fi, Cavo USB-C o Hotspot personale.
- **Inviato**: ciò che l'iPhone sta effettivamente inviando.
- **Necessario per NDI®**: ciò che NDI dovrebbe inviare. Se **Inviato** è molto al di sotto di **Necessario per NDI®**, la rete non regge.
- **Spettatori browser (WebRTC)**: numero di **Spettatori**, **Latenza**, **Perdita di pacchetti** e **Jitter** per chi guarda in un browser o in una sorgente Browser di OBS.
- **Risoluzione**: puoi cambiarla direttamente qui, anche durante la diretta.
- **Consigli** per migliorare la connessione.

:::note[Screenshot]
<!-- SCREENSHOT: the Network sheet with "The stream goes through: Wi-Fi", Sent, Needed by NDI and the Resolution picker -->
Screenshot in arrivo.
:::

## Quanta banda serve?

| Risoluzione | NDI® (per ricevitore) | Browser / RTSP |
|---|---|---|
| 720p | circa **45 Mbit/s** | pochi Mbit/s |
| 1080p | circa **100 Mbit/s** | pochi Mbit/s |
| 4K | circa **400 Mbit/s** | pochi Mbit/s |

NDI invia un'immagine leggermente compressa e di altissima qualità: per questo è veloce e nitido, ma pesante. **Ogni ricevitore NDI** riceve la propria copia: due computer che ricevono l'iPhone in NDI richiedono il doppio della banda.

Il link per browser e RTSP inviano video H.264 compresso, che richiede solo pochi Mbit/s.

## Consigli sul Wi-Fi

- Usa il **Wi-Fi a 5 GHz** (o Wi-Fi 6/6E) invece del 2,4 GHz. Su molti router, la rete a 5 GHz ha "5G" o "5GHz" nel nome.
- Resta **vicino al router**, senza muri in mezzo.
- Collega il **computer al router con un cavo**: così solo l'iPhone è in Wi-Fi.
- Evita le reti affollate (altre persone che fanno streaming o download).
- Se l'immagine si blocca, abbassa la risoluzione a **720p**.

## L'opzione più affidabile: un adattatore Ethernet USB-C

Sugli iPhone con porta USB-C, collega un **adattatore Ethernet USB-C** e collegalo con un cavo al router o allo switch. Lo stream passa allora dal cavo: nessuna interruzione del Wi-Fi, banda sufficiente per 1080p e 4K in NDI.

:::tip
Scegli un adattatore con ricarica passante (una porta USB-C per l'alimentazione), così puoi ricaricare l'iPhone durante le dirette lunghe.
:::

### Come sapere se NDI passa dal cavo

Avvia la diretta e guarda l'indicatore di rete: mostra **Cavo USB-C**. Nel pannello **Rete**, anche **Il flusso passa da** mostra **Cavo USB-C**.

Se indica ancora **Wi-Fi**, disattiva il Wi-Fi sull'iPhone (Centro di Controllo) così tutto passa dal cavo. I link mostrati nell'app (`http://IP:8080`, RTSP) useranno allora l'indirizzo del cavo.

## Hotspot personale

Se non c'è Wi-Fi, puoi attivare l'**Hotspot personale** sull'iPhone e collegarci il computer. L'indicatore mostra **Hotspot personale**. Va bene per il link per browser o RTSP; NDI in 1080p o 4K potrebbe essere troppo pesante.
