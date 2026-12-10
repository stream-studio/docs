---
title: Visuais e LUTs
description: Predefinições de cor, ajustes, suavização da pele e importação da sua própria LUT .cube.
---

O painel **Visual** muda as cores da sua imagem. Os visuais são aplicados a **tudo o que você envia** (NDI®, navegador, RTSP) e você vê o resultado na pré-visualização do iPhone.

Toque no botão **Visual** para abrir o painel.

:::note[Captura de tela]
<!-- SCREENSHOT: the Look panel open on the iPhone, with presets, sliders and the LUT menu -->
Captura de tela em breve.
:::

## Predefinições

Toque em uma predefinição: **Natural** (sem efeito), **Vívido**, **Quente**, **Frio**, **Filme**, **P&B**, **Noir**.

## Ajustes

Ajuste a imagem com os controles deslizantes:

- **Contraste**
- **Saturação** (intensidade das cores)
- **Brilho**
- **Calor** (cores mais frias / mais quentes)

A seta ao lado de cada controle o redefine. O botão **Repor** deixa todo o visual neutro de novo.

## Suavização da pele

O controle **Suavização da pele** suaviza a pele e clareia levemente a imagem. Um pouco já faz muita diferença: comece com pouco.

## Importar uma LUT

Uma LUT (Look-Up Table) é uma correção de cor salva em um arquivo, muitas vezes criada no DaVinci Resolve, Premiere ou Final Cut. O app aceita **LUTs 3D no formato `.cube`**.

1. Salve o arquivo `.cube` no seu iPhone, por exemplo no app **Arquivos** (AirDrop, iCloud Drive, anexo de e-mail…).
2. No painel **Visual**, toque no botão **LUT: nenhuma**.
3. Escolha **Importar uma LUT .cube…** e selecione o arquivo.
4. A LUT é aplicada. Use o controle ao lado do nome dela para ajustar a **intensidade** (de nenhuma a total).

As LUTs importadas ficam no iPhone. Abra o mesmo menu para alternar entre elas, escolha **Nenhuma** para desligar a LUT ou **Eliminar** a atual.

:::caution
Se aparecer **Este ficheiro não é uma LUT 3D .cube válida.**, o arquivo provavelmente é uma LUT 1D ou está em outro formato. Exporte-o novamente como LUT 3D `.cube`.
:::

:::tip[Visual e LUT pelo controle remoto]
Na [página de controle remoto](/pt/ndi-camera/remote-control/), você pode trocar de predefinição, escolher uma LUT importada e ajustar a suavização da pele sem tocar no iPhone.
:::

## Igualar várias câmeras

Quando você filma com vários iPhones (ou um iPhone e outra câmera):

1. Defina a mesma **taxa de quadros** e um **balanço de branco** fixo em todas as câmeras. Veja [Configurações da câmera](/pt/ndi-camera/camera-settings/).
2. Use a exposição em **Bloqueio** ou **Manual** para que o brilho não varie.
3. Aplique o **mesmo visual ou a mesma LUT** em todos os iPhones.
4. Compare as câmeras lado a lado no seu software e ajuste **Calor** e **Brilho** em cada uma até que combinem.

Seu visual fica salvo: ele continua lá na próxima vez que você abrir o app.
