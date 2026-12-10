---
title: Controllo remoto
description: Controlla la videocamera del tuo iPhone da un tablet, un secondo telefono o un computer con la pagina /control.
---

Una volta che il tuo iPhone è sul treppiede, non serve più toccarlo. Apri la **pagina di controllo remoto** su qualsiasi dispositivo della stessa rete e controlla tutto da lì.

## Apri il controllo remoto

1. Apri Stream Studio NDI Camera sull'iPhone (non serve che la diretta sia attiva).
2. Su un tablet, un altro telefono o un computer **sulla stessa rete**, apri il link mostrato in **Impostazioni → Pagine del browser → Controllo remoto**, per esempio:

   ```
   http://192.168.1.42:8080/control
   ```

   Durante la diretta, lo trovi anche nella scheda **Collega il tuo software**.

:::note[Screenshot]
<!-- SCREENSHOT: the remote control page on a phone, with the preview, ON AIR badge, battery and the controls -->
Screenshot in arrivo.
:::

:::tip[Aggiungila alla schermata Home]
Su iPad o iPhone, apri la pagina in Safari e tocca **Condividi → Aggiungi alla schermata Home**. Si apre come un'app, a schermo intero.
:::

## Cosa puoi fare

La pagina di controllo remoto è in inglese: le etichette qui sotto corrispondono a ciò che vedi.

### Diretta e stato

- **Start live / Stop live**. Per interrompere viene chiesta una conferma (**Stop the live?**) per evitare errori.
- **Badge** accanto al nome della videocamera: **OFF**, **LIVE**, **ON AIR** (tally rosso), **PREVIEW** (tally verde) o **PAUSED** (videocamera interrotta, per esempio da una telefonata).
- **Battery**: livello della batteria, con un ⚡ quando è in carica.
- **NDI**: numero di ricevitori NDI®. **Browsers**: numero di spettatori nel browser.
- **Quality**: la risoluzione attuale (720p, 1080p, 4K).
- **Temp.**: lo stato termico dell'iPhone (**OK**, **Warm**, **Hot**, **Critical**).

### Anteprima

Un'anteprima live della videocamera, con un bordo rosso o verde in base al tally. Parte con la diretta (**Live is off · the preview starts with the live**). Togli la spunta da **Show preview** in basso per risparmiare batteria e banda.

### Videocamera

- **⇄ Camera**: passa dalla videocamera anteriore a quella posteriore.
- **Torch**: accende o spegne la luce (se la videocamera ne ha una).
- **Mic**: disattiva o riattiva il microfono (**Mic on** / **Mic off**).
- **Lens**: scegli l'obiettivo (grandangolo, ultra grandangolo, teleobiettivo… a seconda del tuo iPhone).
- Cursore **Zoom**.
- Cursore **Exposure** (luminosità, in modalità Auto) e **Exposure mode**: **Auto**, **Lock** o **Manual**. In Manual, imposta **ISO** e tempo di **Shutter**.
- **Focus**: **Auto**, **Lock** o **Manual** con un cursore.
- **White balance**: un cursore della temperatura in Kelvin (da 2500 K a 9000 K) e un pulsante **Auto**.

### Look

- Preset **Look**: Natural, Vivid, Warm, Cool, Film, B&W, Noir.
- **LUT**: scegli una delle LUT importate sull'iPhone, oppure **None**.
- **Skin smoothing** (levigatura pelle).

### Video

- **Frame rate**: 25, 30, 50 o 60 fps.
- **Stabilization**: Off, Standard o Cinematic.
- **HDR**, **Mirror front** e **Center Stage** (se il tuo iPhone li supporta).

Tutte queste impostazioni sono spiegate in [Impostazioni della videocamera](/it/ndi-camera/camera-settings/) e [Look e LUT](/it/ndi-camera/looks-and-luts/).

## Consigli

- Usa un **tablet o un secondo telefono** come telecomando: sta accanto al computer o in mano sul set.
- Il dispositivo deve essere sulla **stessa rete** dell'iPhone. Se vedi **Camera unreachable · reconnecting…**, controlla il Wi-Fi e che l'app sia aperta sull'iPhone.
- Più persone possono aprire il controllo remoto contemporaneamente. Ogni modifica viene mostrata a tutti.
- Le modifiche fatte sull'iPhone compaiono anche nella pagina di controllo remoto.
- Tieni l'app in primo piano sull'iPhone. Se l'app va in background mentre la diretta è ferma, la pagina si disconnette finché non riapri l'app.
