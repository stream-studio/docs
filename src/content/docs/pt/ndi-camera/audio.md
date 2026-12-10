---
title: Áudio
description: Escolha o microfone, use AirPods ou um microfone com fio, silencie e receba o som no OBS.
---

O Stream Studio NDI Camera pode enviar o som junto com o vídeo. O microfone é **opcional**: se você recusou o acesso ao microfone, ainda pode transmitir só com vídeo.

## Escolher o microfone

1. Toque no botão **Áudio**.
2. Abra o menu **Microphone** e escolha:
   - **Automático**: o iOS escolhe a entrada (por exemplo, seus AirPods assim que conectados). O nome do microfone em uso aparece logo abaixo.
   - **iPhone · microfone frontal**, **iPhone · microfone traseiro** ou **iPhone · microfone inferior**: um dos microfones embutidos do iPhone. Use o que estiver voltado para quem fala.
   - **Fone com fio**, um microfone ou interface de áudio USB-C, ou seus **AirPods** pelo nome.
3. Conectou um microfone novo? Toque em **Refresh** para atualizar a lista.

Se o microfone escolhido for desconectado (AirPods de volta no estojo…), o app volta para **Automático**.

O medidor de nível à direita da tela mostra que o som está chegando.

:::note[Captura de tela]
<!-- SCREENSHOT: the Audio panel with the Microphone menu open (Automatic, iPhone · front mic, AirPods…) -->
Captura de tela em breve.
:::

## AirPods e microfones Bluetooth

AirPods e outros fones Bluetooth funcionam como microfones sem fio, práticos quando quem fala está a alguns metros do iPhone.

- Conecte-os ao iPhone normalmente e depois escolha-os no menu **Microphone** (ou deixe em **Automático**).
- Microfones Bluetooth têm qualidade de som inferior à dos microfones embutidos do iPhone ou de um microfone com fio, e adicionam um pequeno atraso. Para o melhor som, use um microfone com fio USB-C ou Lightning.

## Silenciar

Toque no **botão do microfone** no canto inferior esquerdo. Quando ele está vermelho e riscado, o som está silenciado. Você também pode silenciar pelo [controle remoto](/pt/ndi-camera/remote-control/) com o botão **Mic**.

## Som no OBS

- **Fonte Navegador**: marque **Controlar áudio via OBS** nas propriedades da fonte. O som aparece então no **Mixer de áudio** do OBS. Sem isso, o OBS não captura o som.
- **Fonte NDI®**: o som vem junto com a imagem automaticamente.

:::tip[Som fora de sincronia?]
Se o som estiver adiantado ou atrasado em relação à imagem, use **Propriedades avançadas de áudio** no OBS (clique com o botão direito na fonte no Mixer de áudio) e ajuste o **Sync Offset**.
:::

## Som em outros programas

- **vMix, Wirecast, TriCaster**: a entrada NDI inclui o som.
- **Zoom, Teams, Meet**: veja [Zoom, Teams, Meet](/pt/ndi-camera/zoom-teams-meet/#som).
- **Página no navegador**: se o navegador bloquear a reprodução automática com som, clique em **▶ Play**.

Ainda sem som? Veja [Solução de problemas](/pt/ndi-camera/troubleshooting/#sem-som).
