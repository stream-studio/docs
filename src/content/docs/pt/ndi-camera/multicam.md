---
title: Várias câmeras
description: Use vários iPhones ao mesmo tempo, com nomes únicos e a luz de tally.
---

Use vários iPhones como um sistema de várias câmeras: um plano aberto, um close, uma vista de cima… Cada iPhone roda o Stream Studio NDI Camera e aparece como uma fonte própria.

## 1. Dê um nome único a cada iPhone

Abra **Definições → Nome do dispositivo** em cada iPhone e dê a ele um nome claro e diferente, por exemplo:

- `Cam 1 – Aberto`
- `Cam 2 – Apresentador`
- `Cam 3 – Mesa`

Esse é o nome exibido no OBS, vMix, Zoom e nas ferramentas NDI®. Novas instalações já recebem um nome único (« Stream Studio Cam » seguido de 3 caracteres), mas um nome claro economiza tempo no set.

## 2. Escolha como conectar

| | NDI | Link de navegador |
|---|---|---|
| **Encontrar as câmeras** | Pelo nome, na lista NDI do seu software | Um link por iPhone (cada um tem seu próprio endereço IP) |
| **Luz de tally** | Sim | Não |
| **Rede** | Pesada: cerca de 45 / 100 / 400 Mbit/s por câmera em 720p / 1080p / 4K | Leve: alguns Mbit/s por câmera |
| **Ideal para** | vMix, TriCaster, OBS com DistroAV, em rede cabeada ou Wi-Fi 5 GHz forte | OBS em um Wi-Fi comum |

:::caution[Some a banda]
Com NDI, três iPhones em 1080p precisam de cerca de 300 Mbit/s na mesma rede. Use 720p, Wi-Fi 5 GHz ou [adaptadores Ethernet USB-C](/pt/ndi-camera/network/#a-opção-mais-confiável-um-adaptador-ethernet-usb-c).
:::

## 3. Use a luz de tally

Com NDI, quando o seu software envia o tally:

- uma **borda vermelha** no iPhone (e **No ar** no selo) indica que esta câmera está **ao vivo na saída de programa**;
- uma **borda verde** indica que ela está em **pré-visualização**, pronta para entrar.

Quem está diante da câmera sabe para qual iPhone olhar. A [página de controle remoto](/pt/ndi-camera/remote-control/) mostra o mesmo estado (**ON AIR** / **PREVIEW**).

## Dicas

- Defina a **mesma taxa de quadros** em todos os iPhones (25/50 fps em países de 50 Hz, 30/60 fps em países de 60 Hz).
- Iguale as cores: balanço de branco fixo, exposição bloqueada e o mesmo visual. Veja [Visuais e LUTs](/pt/ndi-camera/looks-and-luts/#igualar-várias-câmeras).
- Abra uma aba de [controle remoto](/pt/ndi-camera/remote-control/) por iPhone em um computador ou tablet para ajustar todas as câmeras de um só lugar.
- Deixe todos os iPhones na tomada em sessões longas.
