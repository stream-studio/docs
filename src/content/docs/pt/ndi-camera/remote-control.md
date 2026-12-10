---
title: Controle remoto
description: Controle a câmera do seu iPhone a partir de um tablet, de um segundo celular ou de um computador com a página /control.
---

Depois que o iPhone está no tripé, você não precisa mais tocar nele. Abra a **página de controle remoto** em qualquer dispositivo na mesma rede e controle tudo por lá.

## Abrir o controle remoto

1. Abra o Stream Studio NDI Camera no iPhone (a transmissão não precisa estar ativa).
2. Em um tablet, outro celular ou um computador **na mesma rede**, abra o link exibido em **Definições → Páginas do navegador → Controlo remoto**, por exemplo:

   ```
   http://192.168.1.42:8080/control
   ```

   Durante a transmissão, ele também aparece no cartão **Conecte seu software**.

:::note[Captura de tela]
<!-- SCREENSHOT: the remote control page on a phone, with the preview, ON AIR badge, battery and the controls -->
Captura de tela em breve.
:::

:::tip[Adicione à tela de início]
Em um iPad ou iPhone, abra a página no Safari e toque em **Compartilhar → Adicionar à Tela de Início**. Ela abre como um app, em tela cheia.
:::

A página de controle remoto está em inglês: os nomes dos botões abaixo são os que você verá nela.

## O que você pode fazer

### Transmissão e status

- **Start live / Stop live**. Parar pede confirmação (**Stop the live?**) para evitar acidentes.
- **Selo** ao lado do nome da câmera: **OFF**, **LIVE**, **ON AIR** (tally vermelho), **PREVIEW** (tally verde) ou **PAUSED** (câmera interrompida, por exemplo por uma ligação).
- Nível da **Battery**, com um ⚡ quando está carregando.
- **NDI**: número de receptores NDI®. **Browsers**: número de espectadores no navegador.
- **Quality**: a resolução atual (720p, 1080p, 4K).
- **Temp.**: o estado de temperatura do iPhone (**OK**, **Warm**, **Hot**, **Critical**).

### Pré-visualização

Uma pré-visualização ao vivo da câmera, com uma borda vermelha ou verde de acordo com o tally. Ela começa junto com a transmissão (**Live is off · the preview starts with the live**). Desmarque **Show preview** na parte de baixo para economizar bateria e banda.

### Câmera

- **⇄ Camera**: alterna entre a câmera frontal e a traseira.
- **Torch**: liga ou desliga a luz (quando a câmera tem uma).
- **Mic**: silencia ou ativa o microfone (**Mic on** / **Mic off**).
- **Lens**: escolha a lente (grande-angular, ultra-angular, teleobjetiva… conforme o seu iPhone).
- Controle de **Zoom**.
- Controle de **Exposure** (brilho, no modo automático) e **Exposure mode**: **Auto**, **Lock** ou **Manual**. Em Manual, ajuste o **ISO** e a velocidade do **Shutter**.
- **Focus**: **Auto**, **Lock** ou **Manual** com um controle deslizante.
- **White balance**: um controle de temperatura em Kelvin (2500 K a 9000 K) e um botão **Auto**.

### Visual

- Predefinições de **Look**: Natural, Vivid, Warm, Cool, Film, B&W, Noir.
- **LUT**: escolha uma das LUTs importadas no iPhone, ou **None**.
- **Skin smoothing**.

### Vídeo

- **Frame rate**: 25, 30, 50 ou 60 fps.
- **Stabilization**: Off, Standard ou Cinematic.
- **HDR**, **Mirror front** e **Center Stage** (quando o seu iPhone é compatível).

Todas essas configurações são explicadas em [Configurações da câmera](/pt/ndi-camera/camera-settings/) e [Visuais e LUTs](/pt/ndi-camera/looks-and-luts/).

## Dicas

- Use um **tablet ou um segundo celular** como controle: ele cabe ao lado do computador ou na sua mão no set.
- O dispositivo precisa estar na **mesma rede** que o iPhone. Se aparecer **Camera unreachable · reconnecting…**, verifique o Wi-Fi e se o app está aberto no iPhone.
- Várias pessoas podem abrir o controle remoto ao mesmo tempo. Cada mudança aparece para todas elas.
- As mudanças feitas no iPhone também aparecem na página de controle remoto.
- Mantenha o app em primeiro plano no iPhone. Se o app for para segundo plano com a transmissão desligada, a página se desconecta até você abrir o app de novo.
