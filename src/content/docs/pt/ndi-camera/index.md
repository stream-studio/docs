---
title: Stream Studio NDI Camera
description: Transforme seu iPhone em uma câmera ao vivo para OBS, vMix, Zoom e muito mais, via NDI®, um link de navegador ou RTSP.
sidebar:
  label: Visão geral
---

O **Stream Studio NDI Camera** transforma seu iPhone em uma câmera ao vivo sem fio. Seu computador recebe a imagem pela rede local, sem cabo e sem placa de captura. Use no OBS Studio, vMix, Wirecast, TriCaster, Zoom, Teams, Meet, VLC ou simplesmente em um navegador.

:::note[Captura de tela]
<!-- SCREENSHOT: the app's main screen in landscape, with the LIVE badge and a receiver connected -->
Captura de tela em breve.
:::

## Três formas de receber a imagem

O app envia a imagem de três formas **ao mesmo tempo**. Escolha a que combina com o seu software.

| | Link de navegador (WebRTC) | NDI® | RTSP |
|---|---|---|---|
| **Endereço** | `http://IP:8080` | Exibido pelo nome, ex.: « Stream Studio Cam A1B » | `rtsp://IP:8554/preview` |
| **Instalar no computador** | Nada | Já vem no vMix, Wirecast, TriCaster. O OBS precisa do plugin DistroAV + NDI Runtime. Zoom/Teams/Meet precisam das NDI Tools. | Nada (VLC ou seu encoder) |
| **Atraso (latência)** | Baixo | O menor | Maior (depende do player) |
| **Luz de tally** | Não | Sim (borda vermelha / verde) | Não |
| **Rede necessária** | Alguns Mbit/s | Cerca de 45 Mbit/s (720p), 100 Mbit/s (1080p), 400 Mbit/s (4K) por receptor | Alguns Mbit/s |
| **Ideal para** | OBS, qualquer navegador, configurações rápidas | Produções com várias câmeras, vMix, TriCaster | VLC, encoders de hardware, gravadores |

:::tip[Na dúvida? Comece pelo link de navegador]
Funciona em qualquer lugar, sem instalar nada, e usa pouca banda. Você pode mudar para NDI depois.
:::

## O que você precisa

- Um iPhone com o **Stream Studio NDI Camera** instalado.
- Um computador (ou tablet, ou TV box) na **mesma rede** que o iPhone:
  - a mesma rede Wi-Fi (5 GHz é o ideal), **ou**
  - um **adaptador Ethernet USB-C** conectado ao iPhone e um cabo até o seu roteador. É a opção mais confiável.
- Quando o app pedir, permita **Câmera**, **Rede local** e (opcionalmente) **Microfone**. Sem a permissão de rede local, seu computador não consegue encontrar o iPhone.

## Início rápido em 2 minutos

1. Abra o app. Na primeira vez, escolha **Onde você quer ver seu iPhone?** (OBS Studio; vMix, Wirecast, TriCaster; Zoom, Teams, Meet; ou VLC ou outro player RTSP) e aceite as permissões.
2. Conecte o iPhone e o computador à mesma rede Wi-Fi.
3. Toque no grande botão **Ao vivo** na parte de baixo da tela. O selo no topo mostra **LIVE** e o nome da sua câmera.
4. Aparece um cartão **Conecte seu software** com os passos exatos e o link para o software que você escolheu. Siga-o:
   - **OBS**: adicione uma fonte Navegador com o link `http://IP:8080`. Veja [OBS Studio](/pt/ndi-camera/obs/).
   - **vMix, Wirecast, TriCaster**: adicione uma entrada NDI. Veja [vMix, Wirecast, TriCaster](/pt/ndi-camera/vmix-wirecast-tricaster/).
   - **Zoom, Teams, Meet**: use o NDI Webcam. Veja [Zoom, Teams, Meet](/pt/ndi-camera/zoom-teams-meet/).
   - **VLC**: abra o link RTSP. Veja [RTSP e VLC](/pt/ndi-camera/rtsp-vlc/).
5. Assim que o seu software se conecta, o selo mostra **1 conectado(s)**. Você está ao vivo!

:::tip
Toque no ícone de compartilhar ao lado de um link para enviá-lo ao seu computador (AirDrop, Mensagens, e-mail…). É mais rápido do que digitar um endereço IP.
:::

## Encontre seus links depois

Os links estão sempre em **Definições → Páginas do navegador**:

- **Pré-visualização OBS / navegador**: `http://IP:8080`
- **Controlo remoto**: `http://IP:8080/control`

`IP` é o endereço do seu iPhone na rede local, por exemplo `192.168.1.42`. O app preenche isso para você.

## A tela principal em resumo

- **Canto superior esquerdo**: status. **Pronto · « nome »** antes da transmissão; **LIVE · nome**, o número de receptores e o indicador de rede durante a transmissão.
- **Canto superior direito**: o botão **?** abre esta ajuda.
- **Barra inferior**: silenciar o microfone, grelha, lanterna · botão **Ao vivo** · zoom −, zoom +, trocar de câmera.
- **Botões de painel** logo acima: **Câmara**, **Áudio**, **Exposição**, **Zoom**, **Foco**, **Visual**, **Ajudas**, **Teleponto** e **Definições**.

## Próximos passos

- [Configurações da câmera](/pt/ndi-camera/camera-settings/): resolução, taxa de quadros, exposição, foco.
- [Controle remoto](/pt/ndi-camera/remote-control/): controle o iPhone a partir de um tablet ou de outro celular.
- [Rede](/pt/ndi-camera/network/): tenha uma imagem fluida, sem quadros perdidos.
- [Solução de problemas](/pt/ndi-camera/troubleshooting/): câmera não encontrada, imagem preta, cintilação…
