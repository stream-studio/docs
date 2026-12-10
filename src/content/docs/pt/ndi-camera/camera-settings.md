---
title: Configurações da câmera
description: Resolução, taxa de quadros, exposição, foco, balanço de branco, lentes, estabilização, HDR, espelho e orientação.
---

A maioria das configurações fica em dois lugares:

- os **botões de painel** acima da barra inferior (**Câmara**, **Exposição**, **Zoom**, **Foco**…): toque em um botão para abrir o painel e toque de novo para fechá-lo;
- **Definições** (o botão de engrenagem): resolução, taxa de quadros e opções de vídeo.

Tudo também pode ser alterado pela [página de controle remoto](/pt/ndi-camera/remote-control/).

## Resolução

**Definições → Resolução** (também disponível tocando no indicador de rede durante a transmissão):

| Opção | Quando usar |
|---|---|
| **720p · recomendado** (padrão) | Funciona na maioria das redes Wi-Fi. |
| **1080p · Wi-Fi 5 GHz rápido** | Mais nítido, exige um Wi-Fi 5 GHz rápido. |
| **4K · cabo USB-C recomendado** | O mais nítido, ideal com um adaptador Ethernet USB-C. Só aparece quando a lente atual suporta 4K. |

A resolução vale para todas as saídas (NDI®, navegador e RTSP). Resoluções mais altas pesam principalmente no NDI, que exige muita banda. Veja [Rede](/pt/ndi-camera/network/).

:::tip
Se você usa a [fonte Navegador do OBS](/pt/ndi-camera/obs/), ajuste a largura e a altura para combinar: 1280 × 720, 1920 × 1080 ou 3840 × 2160.
:::

## Taxa de fotogramas e cintilação

**Definições → Vídeo → Taxa de fotogramas**: **25**, **30** (padrão), **50** ou **60 fps**.

As lâmpadas ligadas à rede elétrica pulsam na frequência da rede. Se a taxa de quadros não combinar, você pode ver **cintilação** ou faixas passando pela imagem.

| Onde você está | Rede elétrica | Escolha |
|---|---|---|
| Europa, África, maior parte da Ásia, Austrália | 50 Hz | **25** ou **50 fps** |
| América do Norte, parte da América do Sul (incluindo o Brasil), Japão (leste: 50 Hz, oeste: 60 Hz) | 60 Hz | **30** ou **60 fps** |

50 e 60 fps deixam o movimento mais fluido, mas consomem mais bateria e banda. Se a lente atual não alcançar a taxa escolhida, o app avisa: **Esta câmara está limitada a … fps nesta resolução.**

## Exposição

Toque no botão **Exposição**. Três modos:

- **Automático**: o iPhone ajusta o brilho sozinho. Use a régua para deixar a imagem mais clara ou mais escura (**Brilho** de −3 a +3 EV).
- **Bloqueio**: congela a exposição atual. O brilho não muda mais quando alguém passa na frente da câmera. Ótimo para um plano fixo.
- **Manual**: ajuste o **ISO** (sensibilidade) com o controle deslizante e escolha a velocidade do **Obturador** (1/25 a 1/2000 s). Ao passar para Manual, o app parte dos valores automáticos atuais, para a imagem não dar um salto.

:::tip[Velocidade do obturador e cintilação]
Com iluminação de 50 Hz, use **1/50** ou **1/100**. Com iluminação de 60 Hz, use **1/60** ou **1/120**. Aumente o ISO se a imagem estiver escura demais, mas ISO mais alto significa mais ruído.
:::

Só aparecem as velocidades de obturador compatíveis com a taxa de quadros: a 50 fps, por exemplo, 1/25 não está disponível.

A exposição e o foco voltam para **Automático** sempre que você abre o app.

## Foco

Toque no botão **Foco**:

- **Automático**: o iPhone mantém o assunto nítido. **Toque na imagem** para focar em um ponto específico.
- **Bloqueio**: o foco fica na distância atual. Útil quando pessoas passam na frente de um assunto fixo (um produto, um quadro branco).
- **Manual**: ajuste a distância de foco com a régua.

Ative o **Focus peaking** no painel **Ajudas** para ver o que está nítido. Veja [Ajudas de imagem](/pt/ndi-camera/assists/).

## Balanço de branco

O balanço de branco faz o branco parecer branco sob qualquer luz.

- Por padrão, o iPhone o ajusta **automaticamente**.
- Na [página de controle remoto](/pt/ndi-camera/remote-control/), use o controle **White balance** para fixar uma temperatura entre 2500 K (luz quente, tungstênio) e 9000 K (sombra, luz fria), e o botão **Auto** para voltar ao automático.
- Para deixar a imagem um pouco mais quente ou mais fria, você também pode usar o controle **Calor** no painel **Visual**. Veja [Visuais e LUTs](/pt/ndi-camera/looks-and-luts/).

:::tip
Em gravações com várias câmeras, defina o mesmo balanço de branco fixo em todos os iPhones para que as cores combinem.
:::

## Lentes e zoom

- Botão **Câmara** → **Lente**: escolha entre as lentes do seu iPhone (grande-angular, ultra-angular, teleobjetiva… conforme o modelo).
- Botão **Trocar de câmera** (canto inferior direito): câmera frontal ↔ traseira.
- **Zoom**: use os botões **Zoom -** / **Zoom +**, ou o botão **Zoom** para uma régua precisa.
- Botão **Lanterna**: acende a luz do iPhone (câmera traseira).

## Palco Central

Em iPhones com câmera frontal compatível, o painel **Câmara** mostra **Palco Central (mantém você no enquadramento)**. Quando ativado, a câmera segue você e o mantém no quadro enquanto você se movimenta.

## Estabilização

**Definições → Vídeo → Estabilização**: **Desativada** (padrão), **Padrão** ou **Cinematográfica**.

A estabilização suaviza tremores com a câmera na mão, mas **adiciona um pequeno atraso** e corta levemente a imagem. Em um tripé, deixe **Desativada**.

## HDR

**Definições → Vídeo → Vídeo HDR** amplia a faixa entre as áreas escuras e claras, por exemplo uma pessoa na frente de uma janela. Disponível apenas nas lentes e resoluções compatíveis.

## Espelho

**Definições → Vídeo → Espelhar a câmara frontal na transmissão** (ativado por padrão). Quando ativado, a imagem da câmera frontal é enviada espelhada, como você se vê no iPhone. Desative se algum texto atrás de você (uma placa, o título de um livro) precisar aparecer legível.

## Orientação

**Definições → Vídeo → Orientação**:

- **Automático**: a transmissão segue a orientação do iPhone no momento em que você inicia a transmissão.
- **Sempre horizontal** ou **Sempre vertical**: o app fica nessa orientação.

Depois que a transmissão começa, a orientação fica **travada**: a imagem não gira se você inclinar o iPhone ou deitá-lo. Para mudar, pare a transmissão, gire o iPhone e comece de novo.

## Nome da câmera

**Definições → Nome do dispositivo** é o nome exibido no OBS, vMix, Zoom e nas ferramentas NDI. Dê um nome diferente a cada iPhone para usar várias câmeras. Veja [Várias câmeras](/pt/ndi-camera/multicam/).
