---
title: NDI ScreenShare
description: Envie a tela, a câmera, as fotos ou um PDF do seu celular para o OBS, vMix ou Wirecast como fonte NDI® pelo Wi-Fi. Sem cabos, sem placa de captura.
sidebar:
  label: Visão geral
---

O **NDI ScreenShare** (chamado **ScreenShare** no iPhone e no iPad) transforma seu celular em uma fonte NDI® na sua rede local. Seu computador recebe a imagem pelo Wi-Fi, sem cabo e sem placa de captura, no OBS Studio, vMix, Wirecast ou em qualquer app que receba NDI.

## Quatro fontes, um só app

Escolha o que enviar. Seu software de produção sempre vê a **mesma fonte NDI**, seja o que for que você compartilhe.

| Fonte | O que envia | Som |
|---|---|---|
| **Tela** | Tudo o que está na sua tela: apps, jogos, apresentações | Som dos seus apps (e sua voz no iPhone, se você ativar o microfone) |
| **Câmera** | Câmera frontal ou traseira, ao vivo, em 1080p | Microfone do celular (opcional) |
| **Fotos** | Uma apresentação de fotos da sua biblioteca, em 1080p | Nenhum |
| **PDF** | Seus slides, página por página, em 1080p | Nenhum |

No Android, essas fontes se chamam **Screen**, **Camera**, **Photos** e **PDF**. Detalhes de cada fonte: [As quatro fontes](/pt/ndi-screenshare/sources/).

## iPhone/iPad ou Android: o que muda

| | iPhone e iPad | Android |
|---|---|---|
| **Nome do app** | ScreenShare | NDI ScreenShare |
| **Nome da fonte NDI** | « SEU-DISPOSITIVO (Screenshare) » | « SEU-DISPOSITIVO (Android Screen) » |
| **Iniciar o compartilhamento de tela** | Pelo menu **Iniciar Transmissão** do iOS | Botão **Start Streaming**, depois o pedido de captura de tela do Android |
| **Compartilhamento de tela em segundo plano** | Sim, você pode sair do app | Sim, uma notificação mostra que você está ao vivo |
| **Câmera, Fotos, PDF** | Mantenha o app aberto | Continuam transmitindo em segundo plano |
| **Web Viewer (link de navegador)** | Não | Sim, veja [Web Viewer](/pt/ndi-screenshare/web-viewer/) |

A primeira parte do nome da fonte NDI é o nome do seu dispositivo na rede, então ela muda de um celular para outro. A parte entre parênteses é sempre a mesma.

## O que você precisa

- Um celular ou tablet com o app instalado: iPhone ou iPad com iOS 17.5 ou posterior, ou Android 12 ou posterior.
- Um computador na **mesma rede** que o celular (mesmo Wi-Fi, de preferência 5 GHz; o computador também pode estar ligado por cabo ao mesmo roteador).
- NDI no computador:
  - **OBS Studio**: o plugin gratuito **DistroAV** e o **NDI Runtime**. Veja [OBS Studio](/pt/ndi-screenshare/obs/).
  - **vMix** e **Wirecast**: nada para instalar, eles recebem NDI nativamente. Veja [vMix e Wirecast](/pt/ndi-screenshare/vmix-wirecast/).
- Quando o app pedir, permita o acesso à **Rede local** (iPhone/iPad). Sem isso, o computador não consegue encontrar o celular.

## Início rápido

### No iPhone e no iPad

1. Abra o **ScreenShare**. Na primeira vez, a introdução pede acesso à **Rede local**: toque em **Permitir rede local**.
2. Conecte o iPhone e o computador à mesma rede Wi-Fi.
3. Escolha o bloco **Tela** e toque em **Iniciar**. O menu de transmissão do iOS se abre: escolha **ScreenShare**, ative o microfone se quiser enviar sua voz e toque em **Iniciar Transmissão**.
4. No computador, adicione uma fonte NDI e escolha « SEU-DISPOSITIVO (Screenshare) ». No OBS: **Fontes → + → NDI™ Source**. Veja [OBS Studio](/pt/ndi-screenshare/obs/).
5. O app mostra **AO VIVO** e o número de **Receptores NDI**. Você está ao vivo!

Para parar, toque em **Parar** no app, ou no indicador vermelho de gravação no topo da tela.

### No Android

1. Abra o **NDI ScreenShare** e escolha **Screen** (Tela) na barra inferior.
2. Conecte o celular e o computador à mesma rede Wi-Fi.
3. Escolha **Portrait** (retrato) ou **Landscape** (paisagem) e toque em **Start Streaming** (iniciar transmissão).
4. Na primeira vez, o app explica o **Sound of your apps** (som dos seus apps): toque em **Allow** (permitir) para enviar o som dos seus apps, ou em **Continue without sound** (continuar sem som). Depois aceite o pedido de captura de tela do Android.
5. No computador, adicione uma fonte NDI e escolha « SEU-DISPOSITIVO (Android Screen) ». Seu software não tem NDI? Use o link do [Web Viewer](/pt/ndi-screenshare/web-viewer/).
6. O app mostra o número de **NDI receivers** (receptores NDI) e de **Web viewers** (espectadores web). Uma notificação fica visível enquanto você está ao vivo, com um botão **Stop**.

:::tip[Ative o Não Perturbe]
Quando você compartilha a tela, as notificações que aparecem também são enviadas. Ative o **Não Perturbe** antes de entrar ao vivo.
:::

:::note[Versão grátis]
O app é gratuito e todas as fontes funcionam. A versão grátis adiciona uma marca d’água à imagem; o [ScreenShare Pro](/pt/ndi-screenshare/pro/) a remove.
:::

## Próximos passos

- [OBS Studio](/pt/ndi-screenshare/obs/): instale o DistroAV e adicione a fonte NDI.
- [vMix e Wirecast](/pt/ndi-screenshare/vmix-wirecast/): adicione uma entrada NDI.
- [Web Viewer](/pt/ndi-screenshare/web-viewer/) (Android): assista em qualquer navegador, ou no OBS sem NDI.
- [Solução de problemas](/pt/ndi-screenshare/troubleshooting/): fonte não visível, atraso, sem som, marca d’água.

---

NDI® é uma marca registrada da Vizrt NDI AB.
