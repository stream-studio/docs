---
title: Look e LUT
description: Preset di colore, regolazioni, levigatura pelle e importazione della tua LUT .cube.
---

Il pannello **Look** cambia i colori della tua immagine. I look vengono applicati a **tutto ciò che invii** (NDI®, browser, RTSP) e vedi il risultato nell'anteprima dell'iPhone.

Tocca il chip **Look** per aprire il pannello.

:::note[Screenshot]
<!-- SCREENSHOT: the Look panel open on the iPhone, with presets, sliders and the LUT menu -->
Screenshot in arrivo.
:::

## Preset

Tocca un preset: **Naturale** (nessun effetto), **Vivido**, **Caldo**, **Freddo**, **Pellicola**, **B/N**, **Noir**.

## Regolazioni

Perfeziona l'immagine con i cursori:

- **Contrasto**
- **Saturazione** (intensità dei colori)
- **Luminosità**
- **Calore** (colori più freddi / più caldi)

La freccia accanto a ogni cursore lo reimposta. Il pulsante **Ripristina** riporta l'intero look al neutro.

## Levigatura pelle

Il cursore **Levigatura pelle** ammorbidisce la pelle e schiarisce leggermente l'immagine. Ne basta poco: inizia con valori bassi.

## Importa una LUT

Una LUT (Look-Up Table) è una correzione colore salvata in un file, spesso creata in DaVinci Resolve, Premiere o Final Cut. L'app accetta **LUT 3D in formato `.cube`**.

1. Salva il file `.cube` sul tuo iPhone, per esempio nell'app **File** (AirDrop, iCloud Drive, allegato e-mail…).
2. Nel pannello **Look**, tocca il pulsante **LUT: nessuna**.
3. Scegli **Importa una LUT .cube…** e seleziona il file.
4. La LUT viene applicata. Usa il cursore accanto al suo nome per regolare l'**intensità** (da nulla a piena).

Le LUT importate restano sull'iPhone. Apri lo stesso menu per passare dall'una all'altra, scegli **Nessuna** per disattivare la LUT, oppure elimina quella attuale con **Elimina …**.

:::caution
Se vedi **Questo file non è una LUT 3D .cube valida.**, probabilmente il file è una LUT 1D o in un altro formato. Esportala di nuovo come LUT 3D `.cube`.
:::

:::tip[Look e LUT dal controllo remoto]
Nella [pagina di controllo remoto](/it/ndi-camera/remote-control/) puoi cambiare preset, scegliere una LUT importata e regolare la levigatura pelle senza toccare l'iPhone.
:::

## Uniformare più videocamere

Quando riprendi con più iPhone (o con un iPhone e un'altra videocamera):

1. Imposta la stessa **frequenza fotogrammi** e un **bilanciamento del bianco** fisso su ogni videocamera. Vedi [Impostazioni della videocamera](/it/ndi-camera/camera-settings/).
2. Usa l'esposizione **Blocco** o **Manuale** così la luminosità non varia.
3. Applica **lo stesso look o la stessa LUT** su ogni iPhone.
4. Confronta le videocamere affiancate nel tuo software e regola **Calore** e **Luminosità** su ciascuna finché non corrispondono.

Il tuo look viene salvato: lo ritrovi la prossima volta che apri l'app.
