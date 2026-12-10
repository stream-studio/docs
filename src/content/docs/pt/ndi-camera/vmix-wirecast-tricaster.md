---
title: vMix, Wirecast, TriCaster
description: Adicione seu iPhone como entrada NDI® no vMix, Wirecast ou TriCaster.
---

O vMix, o Wirecast e o TriCaster suportam NDI® nativamente: **não há nada para instalar**. Seu iPhone aparece como uma fonte NDI na rede.

## Antes de começar

- O iPhone e o computador estão na **mesma rede**. O NDI precisa de uma conexão rápida: Wi-Fi 5 GHz ou um adaptador Ethernet USB-C. Veja [Rede](/pt/ndi-camera/network/).
- O Stream Studio NDI Camera está aberto no iPhone.

## Passos

1. No iPhone, toque em **Ao vivo**. O selo mostra **LIVE** e o nome da sua câmera, por exemplo « Stream Studio Cam A1B ».
2. No seu software, adicione uma entrada NDI:
   - **vMix**: **Add Input → NDI** e selecione « Stream Studio Cam A1B ».
   - **Wirecast**: adicione um novo shot e escolha o seu iPhone entre as fontes NDI.
   - **TriCaster**: na configuração de uma entrada, escolha o seu iPhone entre as fontes NDI da rede.
3. A imagem aparece. No iPhone, o selo mostra **1 conectado(s)**.

:::note[Captura de tela]
<!-- SCREENSHOT: vMix "Add Input" window, NDI tab, with the iPhone selected -->
Captura de tela em breve.
:::

## Luz de tally

Quando o seu software envia informações de tally, o iPhone as mostra:

- **Borda vermelha** e **No ar** no selo: sua câmera está ao vivo na saída de programa.
- **Borda verde**: sua câmera está em pré-visualização, pronta para entrar.

Isso ajuda quem está diante da câmera a saber quando está no ar. Veja [Várias câmeras](/pt/ndi-camera/multicam/).

## Dicas

- Renomeie a câmera em **Definições → Nome do dispositivo** (por exemplo "Cam 1 – Apresentador"). O novo nome é o que o seu software mostra.
- Se a imagem travar ou engasgar, reduza a resolução para **720p** ou use um cabo. O app mostra uma faixa vermelha **Rede saturada** quando a rede não dá conta.
- A imagem segue a orientação do iPhone no momento em que você inicia a transmissão. Para enviar sempre na horizontal, defina **Definições → Orientação → Sempre horizontal**.

:::tip[Sem NDI? Use o link de navegador]
O vMix também pode mostrar uma página web como entrada (**Web Browser**). Use o link `http://IP:8080` do app, assim como na [fonte Navegador do OBS](/pt/ndi-camera/obs/). Você perde a luz de tally, mas precisa de muito menos banda.
:::

Se o seu iPhone não aparecer na lista, veja [Câmera não encontrada](/pt/ndi-camera/troubleshooting/#câmera-não-encontrada-no-obs-vmix-ou-zoom).
