---
title: Web Viewer (Android)
description: Guarda lo stream del tuo telefono Android in qualsiasi browser web o in una sorgente Browser di OBS, con un link privato. NDI® non necessario.
---

:::note[Solo Android]
Il Web Viewer è disponibile in **NDI ScreenShare per Android**. Non esiste su iPhone e iPad: lì usa NDI® ([OBS Studio](/it/ndi-screenshare/obs/), [vMix e Wirecast](/it/ndi-screenshare/vmix-wirecast/)).
:::

Il **Web Viewer** mostra il tuo stream in un browser web, insieme a NDI. Niente da installare: funziona in Chrome, Edge, Safari o Firefox su un computer, un tablet o un altro telefono, e in una **sorgente Browser di OBS**. È comodo quando NDI non è disponibile, o per mostrare lo stream a qualcuno nella stanza.

## Il tuo link privato

La scheda **Web Viewer** nell'app mostra il tuo link, per esempio:

```text
http://192.168.1.42:8080/?k=Ab3dEf…
```

- `192.168.1.42` è l'indirizzo del telefono sulla tua Wi-Fi.
- `8080` è la porta del Web Viewer.
- `?k=…` è la tua **chiave privata**. **Private link: only people with this link can watch.** (link privato: solo chi ha questo link può guardare). Senza la chiave, il browser mostra solo **Access key required**.

Il link funziona mentre trasmetti. Resta lo stesso da una sessione all'altra, quindi puoi salvarlo in OBS o tra i preferiti. Se il telefono ottiene un nuovo indirizzo sulla rete (nuova Wi-Fi, riavvio del router), l'inizio del link cambia: copialo di nuovo.

:::tip[Non togliere la chiave]
Copia sempre il link **completo** con il pulsante **Copy** (Copia). Non rimuovere la parte finale `?k=…`.
:::

## Guarda in un browser

1. Sul telefono, avvia lo streaming (**Start Streaming**).
2. Nella scheda **Web Viewer**, tocca **Copy** e invia il link al computer (e-mail, messaggistica…), oppure digitalo.
3. Apri il link in un browser su un dispositivo connesso alla **stessa rete Wi-Fi**.
4. L'immagine appare. Se il browser mostra **▶ Click to Play**, cliccaci sopra (a volte i browser bloccano la riproduzione con audio finché non clicchi).

La scheda indica quanti spettatori sono connessi (**1 viewer connected**) e il contatore **Web viewers** appare sotto l'anteprima. Fino a **4 spettatori** possono guardare contemporaneamente.

## Usalo in OBS (senza NDI)

1. Sotto **Fonti**, clicca su **+** e scegli **Browser**.
2. In **URL**, incolla il link completo.
3. Imposta **Larghezza** e **Altezza** in base allo stream: **1920 × 1080** in orizzontale e per Foto e PDF, **1080 × 1920** per lo schermo o la fotocamera in verticale.
4. Spunta **Controlla l'audio tramite OBS** per avere l'audio in OBS.
5. Clicca su **OK**.

Lo stesso link funziona in vMix come input **Web Browser**.

## Crea un nuovo link

Hai dato il link a qualcuno e vuoi escluderlo? Interrompi lo streaming, poi tocca **New link** (nuovo link) nella scheda Web Viewer. Il vecchio link smette di funzionare. (**New link** è disattivato durante lo streaming.) Ricordati di aggiornare l'URL in OBS.

## Web Viewer o NDI?

| | Web Viewer | NDI® |
|---|---|---|
| **Da installare sul computer** | Niente | DistroAV + NDI Runtime per OBS; niente per vMix, Wirecast |
| **Funziona in** | Qualsiasi browser, sorgente Browser di OBS, Web Browser di vMix | OBS (con DistroAV), vMix, Wirecast, NDI Tools… |
| **Rete** | Più leggero (video compresso) | Richiede più banda |
| **Ritardo** | Basso | Il più basso |
| **Spettatori** | Fino a 4 | Più ricevitori NDI |

## Se non funziona

- **Connect your phone to Wi-Fi to get the Web Viewer link.** Il telefono non è connesso alla Wi-Fi: il Web Viewer funziona solo su una rete locale.
- **Access key required**: il link è stato tagliato. Copia di nuovo il link completo dall'app.
- **Disconnected. Reconnecting...**: lo streaming è stato interrotto, oppure il telefono ha perso la Wi-Fi. Riavvia lo streaming; la pagina si ricollega da sola.
- La pagina non si carica affatto: controlla che il computer sia sulla **stessa Wi-Fi** e che la rete non isoli i dispositivi (Wi-Fi ospiti). Vedi [Risoluzione dei problemi](/it/ndi-screenshare/troubleshooting/).
