---
title: Risoluzione dei problemi
description: Soluzioni ai problemi più comuni. Videocamera non trovata, immagine nera, sfarfallio, surriscaldamento, errori RTSP e audio.
---

## Videocamera non trovata in OBS, vMix o Zoom

Il tuo iPhone non compare nell'elenco delle sorgenti NDI®, oppure il link per browser non si carica.

1. **La diretta è attiva?** Tocca **In diretta** sull'iPhone. NDI e RTSP funzionano solo durante la diretta.
2. **L'accesso alla rete locale è consentito?** Se l'app mostra **Rete locale bloccata: il computer non vede questo iPhone. Apri Impostazioni**, toccalo, poi attiva **Rete locale** per l'app nelle Impostazioni di iOS.
3. **Stessa rete?** L'iPhone e il computer devono essere sulla **stessa rete Wi-Fi** (non uno sulla rete a 2,4 GHz e l'altro su una rete ospiti separata, e non su dati cellulare).
4. **Wi-Fi ospiti o Wi-Fi pubblico?** Le reti di hotel, uffici, scuole e quelle per ospiti usano spesso l'**isolamento dei client**: i dispositivi non si vedono tra loro. Usa un'altra rete, un router personale o l'hotspot personale dell'iPhone.
5. **VPN?** Disattiva qualsiasi VPN sul computer e sull'iPhone. Una VPN può nascondere la rete locale.
6. **Firewall?** Su Windows, consenti OBS, vMix o NDI Tools sulle **reti private** quando Windows lo chiede. Assicurati che il tuo Wi-Fi sia impostato come rete **Privata**, non Pubblica. Su Mac, controlla **Impostazioni di Sistema → Rete → Firewall** e consenti l'accesso alla **Rete locale** per OBS in **Privacy e sicurezza**.
7. **Prova il link per browser**: apri `http://IP:8080` sul computer. Se funziona, la rete è a posto e il problema riguarda NDI (plugin, NDI Runtime o firewall). Se non funziona, il computer non riesce proprio a raggiungere l'iPhone.
8. **Riavvia**: chiudi e riapri l'app, e riavvia OBS / vMix dopo aver installato gli strumenti NDI.

:::tip
In OBS con NDI, controlla anche che siano installati sia **DistroAV** sia l'**NDI Runtime**. Vedi [OBS Studio](/it/ndi-camera/obs/#preferisci-ndi).
:::

## Immagine nera nella sorgente Browser di OBS

- **La diretta non è avviata.** La sorgente resta nera finché non tocchi **In diretta**, poi l'immagine appare da sola.
- **Link sbagliato.** Controlla l'URL nelle proprietà della sorgente. Deve corrispondere esattamente a **Impostazioni → Pagine del browser → Anteprima OBS / browser**. L'indirizzo IP può cambiare se l'iPhone si ricollega al Wi-Fi.
- **L'app è in background.** Tieni Stream Studio NDI Camera aperta sull'iPhone.
- **Aggiorna la sorgente.** Nelle proprietà della sorgente, clicca su **Aggiorna la cache della pagina corrente**, oppure apri il link in un browser normale per vedere il messaggio di stato (**Waiting for the live to start…**, **Camera offline · reconnecting…**).

## L'immagine sfarfalla

Lo sfarfallio o le bande che scorrono sono causati da luci alimentate a 50 o 60 Hz.

- Imposta la **frequenza fotogrammi** in base alla tua rete elettrica: **25 o 50 fps** nei paesi a 50 Hz (Europa…), **30 o 60 fps** nei paesi a 60 Hz (Nord America…).
- Con l'esposizione **Manuale**, usa un tempo di otturazione di **1/50 o 1/100** (50 Hz) oppure **1/60 o 1/120** (60 Hz).

Vedi [Impostazioni della videocamera](/it/ndi-camera/camera-settings/#frequenza-fotogrammi-e-sfarfallio).

## L'immagine si blocca o perde fotogrammi

- Guarda l'indicatore di rete. Arancione o rosso significa che la rete non regge.
- Abbassa la risoluzione a **720p**, usa il **Wi-Fi a 5 GHz** o un **adattatore Ethernet USB-C**.
- Valuta il [link per browser](/it/ndi-camera/obs/) al posto di NDI: richiede molta meno banda.

Vedi [Rete](/it/ndi-camera/network/).

## L'iPhone si scalda o la batteria si scarica

Lo streaming video è impegnativo. Quando l'iPhone si scalda troppo, l'app mostra **Il tuo iPhone si sta scaldando: togli la cover, abbassa la luminosità o spostalo in un luogo più fresco.** Sotto il 20 % di batteria (quando non è in carica), mostra **Batteria …%: collega il tuo iPhone.**

- **Collega l'iPhone all'alimentazione** per qualsiasi diretta più lunga di qualche minuto.
- **Togli la cover** per far uscire il calore.
- Tienilo lontano dalla luce diretta del sole e dalle luci che scaldano.
- Abbassa la **risoluzione** (720p) e la **frequenza fotogrammi** (25 o 30 fps).
- Disattiva ciò che non ti serve: **Video HDR**, **Stabilizzazione**, look pesanti.
- Nella [pagina di controllo remoto](/it/ndi-camera/remote-control/), **Temp.** mostra lo stato termico (OK, Warm, Hot, Critical).

## Videocamera interrotta

**Videocamera interrotta (chiamata o altra app). Il flusso riprende automaticamente.** iOS ha messo in pausa la videocamera, per esempio durante una telefonata o quando un'altra app ha usato la videocamera. Lo stream torna da solo subito dopo.

:::tip
Attiva **Non disturbare** o **Modalità aereo + Wi-Fi** durante le dirette importanti per evitare le chiamate.
:::

## RTSP: errore 503 o avvio lento

- RTSP è disponibile solo **mentre la diretta è attiva**. Avvia prima la diretta.
- Subito dopo l'avvio della diretta, il lettore può mostrare un errore come **503 Service Unavailable** o impiegare qualche secondo prima che l'immagine appaia. Aspetta qualche secondo e riapri il link.
- Controlla il link: `rtsp://IP:8554/preview`, con l'IP mostrato nell'app.
- Alcuni lettori fanno buffering di diversi secondi di default. Vedi [RTSP e VLC](/it/ndi-camera/rtsp-vlc/) per un comando ffplay a basso ritardo.

## Nessun audio

- Controlla che il **pulsante del microfono** non sia rosso (audio disattivato).
- Controlla che l'app abbia l'**accesso al microfono**: in iOS, **Impostazioni → Privacy e sicurezza → Microfono**.
- Nel pannello **Audio**, controlla il **Microphone** selezionato e guarda l'indicatore di livello mentre parli.
- **Sorgente Browser di OBS**: spunta **Controlla l'audio tramite OBS** e verifica che la sorgente non sia silenziata nel Mixer audio.
- **Browser**: clicca su **▶ Play** se compare.
- **AirPods**: assicurati che siano collegati all'iPhone, non al computer.

Vedi [Audio](/it/ndi-camera/audio/).

## Ancora bloccato?

Tocca **Impostazioni → Supporto** nell'app per contattarci. Indicaci il modello del tuo iPhone, il software che usi (OBS, vMix…) e se l'iPhone usa il Wi-Fi o un cavo.
