---
title: Le quattro sorgenti
description: Condividi lo schermo, la fotocamera con l'audio, una presentazione di foto o delle slide PDF come sorgente NDI®, su iPhone, iPad e Android.
---

NDI ScreenShare invia **una sorgente alla volta**. Sceglila prima di iniziare: durante la diretta il selettore delle sorgenti è bloccato (**Interrompi la trasmissione per cambiare sorgente.** su iPhone, **Stop streaming to change the source.** su Android).

Qualunque sia la sorgente, il tuo software vede la **stessa sorgente NDI**: puoi passare dallo schermo a un PDF senza toccare OBS o vMix.

## Schermo

Tutto ciò che è sullo schermo: app, giochi, presentazioni, con l'audio delle tue app.

### Su iPhone e iPad

1. Scegli il riquadro **Schermo** e tocca **Avvia**.
2. Si apre il menu di trasmissione di iOS. Scegli **ScreenShare**.
3. Per inviare anche la tua voce, attiva il **microfono** in questo menu.
4. Tocca **Avvia trasmissione**. Dopo un breve conto alla rovescia, tutto ciò che è sullo schermo viene inviato.

Ora puoi uscire dall'app e aprire quella che vuoi mostrare: lo schermo continua a essere condiviso. Per interrompere, torna su ScreenShare e tocca **Interrompi**, oppure tocca l'indicatore rosso in alto sullo schermo e interrompi la trasmissione.

:::caution[Immagine nera in alcune app]
Le app che proteggono i loro video (la maggior parte dei servizi di streaming) inviano un'immagine nera: è la loro protezione anticopia, non un bug.
:::

### Su Android

1. Nella barra in basso, scegli **Screen** (Schermo).
2. Scegli **Portrait** (verticale) o **Landscape** (orizzontale), in base a come terrai il telefono.
3. Tocca **Start Streaming** (avvia lo streaming).
4. La prima volta, la schermata **Sound of your apps** (l'audio delle tue app) spiega perché Android ha bisogno del permesso per il microfono per acquisire l'audio delle tue app. Non viene registrato nulla: l'audio va direttamente al ricevitore. Tocca **Allow** (Consenti), oppure **Continue without sound** (continua senza audio) per condividere solo l'immagine.
5. Accetta la richiesta di acquisizione dello schermo di Android.

Durante la diretta resta visibile una notifica (**Sharing your screen**); il suo pulsante **Stop** termina lo streaming. Anche Android può interrompere l'acquisizione da solo, per esempio dall'indicatore nella barra di stato o quando blocchi il telefono.

:::note
Alcune app non permettono ad Android di acquisirne l'audio o l'immagine. In quel caso restano mute o nere nello stream.
:::

## Fotocamera

La fotocamera anteriore o posteriore, in diretta in 1080p, con il microfono del telefono.

1. Scegli **Fotocamera** (**Camera** su Android).
2. Scegli **Fotocamera anteriore** o **Fotocamera posteriore** (**Front camera** / **Back camera** su Android). Su Android, scegli anche **Portrait** o **Landscape**.
3. Scegli **Audio attivato** o **Audio disattivato** (**Sound on** / **Sound off** su Android).
4. Tocca **Avvia fotocamera** (iPhone/iPad) o **Start Streaming** (Android). L'anteprima appare all'avvio della trasmissione.

La prima volta, l'app chiede l'accesso alla **fotocamera** e al **microfono**. Se rifiuti il microfono, puoi comunque trasmettere senza audio; l'app mostra **Attiva audio** per permetterti di consentirlo in seguito. Se hai rifiutato l'accesso alla fotocamera, l'app mostra **Per questa sorgente serve l’accesso alla fotocamera. Puoi consentirlo nelle impostazioni dell’app.** con un pulsante per aprire le impostazioni.

:::tip[Ti servono controlli professionali della fotocamera?]
Per messa a fuoco ed esposizione manuali, bilanciamento del bianco, zoom e 4K, usa la nostra app [NDI Camera](/it/ndi-camera/).
:::

## Foto

Una presentazione che controlli dal telefono.

1. Scegli **Foto** (**Photos** su Android), poi **Scegli foto** (**Choose photos**) e selezionale nella libreria o nella galleria.
2. Tocca **Avvia foto** (iPhone/iPad) o **Start Streaming** (Android).
3. Usa **Precedente** e **Avanti** (**Previous** / **Next** su Android) per cambiare foto. Il contatore indica dove sei, per esempio **Foto 2 / 8**.

Ogni foto viene inviata in **1920 × 1080**, centrata su sfondo nero (le foto verticali hanno bande nere ai lati). Usa **Cambia foto** (**Change photos**) per scegliere un'altra selezione.

## PDF

Presenta un PDF come slide: sfoglia le pagine dal telefono, il ricevitore mostra la pagina corrente in 1080p.

1. Scegli **PDF**, poi **Apri un PDF** (**Open a PDF** su Android) e scegli il file (app File, Google Drive…).
2. Tocca **Avvia PDF** (iPhone/iPad) o **Start Streaming** (Android).
3. Usa **Precedente** e **Avanti** per sfogliare le pagine (**Pagina 3 / 12**).

Ogni pagina viene inviata in **1920 × 1080**, centrata nell'inquadratura (bande bianche su iPhone e iPad, bande nere su Android). Esporta le slide in PDF da PowerPoint, Keynote o Presentazioni Google in **16:9** per riempire tutta l'inquadratura. Usa **Apri un altro PDF** (**Open another PDF**) per cambiare file.

Se vedi **Impossibile aprire questo PDF (file protetto o danneggiato).** (su Android: **This PDF could not be opened (protected or damaged file).**), rimuovi la protezione con password o esporta di nuovo il PDF.

## Buono a sapersi

- **Su iPhone e iPad**, Fotocamera, Foto e PDF vengono inviati dall'app stessa: tieni ScreenShare **aperta e in primo piano**. Solo la sorgente **Schermo** continua a funzionare quando esci dall'app.
- **Su Android**, tutte le sorgenti continuano a trasmettere in background. La notifica mostra cosa viene inviato (**Sharing your screen**, **Streaming your camera**, **Streaming photos / PDF**) e ha un pulsante **Stop**.
- La versione gratuita aggiunge una filigrana a tutte le sorgenti. Vedi [ScreenShare Pro](/it/ndi-screenshare/pro/).
