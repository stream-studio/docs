---
title: Rede
description: O indicador de rede, quanta banda cada modo precisa, dicas de Wi-Fi e uso de um adaptador Ethernet USB-C.
---

Sua imagem viaja pela rede local. Uma boa rede significa uma imagem fluida; uma rede saturada significa quadros perdidos e travamentos.

## O indicador de rede

Durante a transmissão, um **indicador de rede** aparece ao lado do selo **LIVE**. Ele mostra:

- **por onde o fluxo sai do iPhone**: **Wi-Fi**, **Cabo USB-C** ou **Acesso pessoal**;
- a **velocidade de envio** atual, por exemplo **Wi-Fi · 42 Mbit/s**.

A cor indica se a rede está dando conta do NDI®:

| Cor | Significado |
|---|---|
| Cinza | Ainda não há receptor NDI: nada a medir. |
| Verde | **A conexão acompanha o fluxo.** |
| Laranja | **A conexão está no limite: algumas imagens podem ser perdidas.** |
| Vermelho | **A conexão está saturada: imagens estão sendo perdidas. Reduza a resolução ou use um cabo.** |

Quando a rede fica saturada, aparece uma faixa vermelha: **Rede saturada: imagens perdidas. Mudar para 720p**. Toque nela para mudar para 720p com um toque.

:::note
O indicador mede o fluxo NDI. O navegador e o RTSP usam muito menos banda e raramente saturam a rede.
:::

## Detalhes da rede

Toque no indicador para abrir a tela **Rede**:

- **O fluxo passa por**: Wi-Fi, Cabo USB-C ou Acesso pessoal.
- **Enviado**: o que o iPhone está realmente enviando.
- **Necessário para NDI®**: o que o NDI deveria estar enviando. Se **Enviado** estiver muito abaixo de **Necessário**, a rede não está dando conta.
- **Espectadores no navegador (WebRTC)**: número de **Espectadores**, **Latência**, **Perda de pacotes** e **Jitter** de quem assiste em um navegador ou em uma fonte Navegador do OBS.
- **Resolução**: mude aqui mesmo, até durante a transmissão.
- **Dicas** para melhorar a conexão.

:::note[Captura de tela]
<!-- SCREENSHOT: the Network sheet with "The stream goes through: Wi-Fi", Sent, Needed by NDI and the Resolution picker -->
Captura de tela em breve.
:::

## Quanta banda?

| Resolução | NDI® (por receptor) | Navegador / RTSP |
|---|---|---|
| 720p | cerca de **45 Mbit/s** | alguns Mbit/s |
| 1080p | cerca de **100 Mbit/s** | alguns Mbit/s |
| 4K | cerca de **400 Mbit/s** | alguns Mbit/s |

O NDI envia uma imagem pouco comprimida e de altíssima qualidade: por isso é rápido e nítido, mas pesado. **Cada receptor NDI** recebe sua própria cópia: dois computadores recebendo o iPhone em NDI precisam do dobro da banda.

O link de navegador e o RTSP enviam vídeo H.264 comprimido, que precisa de apenas alguns Mbit/s.

## Dicas de Wi-Fi

- Use **Wi-Fi 5 GHz** (ou Wi-Fi 6/6E) em vez de 2,4 GHz. Em muitos roteadores, a rede de 5 GHz tem "5G" ou "5GHz" no nome.
- Fique **perto do roteador**, sem paredes no caminho.
- Ligue o **computador ao roteador com um cabo**: assim só o iPhone fica no Wi-Fi.
- Evite redes sobrecarregadas (outras pessoas transmitindo ou baixando arquivos).
- Se a imagem travar, reduza a resolução para **720p**.

## A opção mais confiável: um adaptador Ethernet USB-C

Em iPhones com porta USB-C, conecte um **adaptador Ethernet USB-C** e ligue-o ao seu roteador ou switch com um cabo. O fluxo passa então pelo cabo: sem quedas de Wi-Fi e com banda suficiente para 1080p e 4K em NDI.

:::tip
Escolha um adaptador com passagem de energia (uma porta USB-C para carregar), assim você pode carregar o iPhone durante transmissões longas.
:::

### Como saber se o NDI passa pelo cabo

Inicie a transmissão e olhe o indicador de rede: ele mostra **Cabo USB-C**. Na tela **Rede**, **O fluxo passa por** também mostra **Cabo USB-C**.

Se ainda aparecer **Wi-Fi**, desative o Wi-Fi do iPhone (Central de Controle) para que tudo use o cabo. Os links exibidos no app (`http://IP:8080`, RTSP) passam então a usar o endereço do cabo.

## Acesso pessoal

Se não houver Wi-Fi, você pode ativar o **Acesso Pessoal** no iPhone e conectar o computador a ele. O indicador mostra **Acesso pessoal**. Funciona bem para o link de navegador ou o RTSP; NDI em 1080p ou 4K pode ser pesado demais.
