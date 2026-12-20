---
title: As quatro fontes
description: Compartilhe sua tela, sua câmera com som, uma apresentação de fotos ou slides em PDF como fonte NDI®, no iPhone, iPad e Android.
---

O NDI ScreenShare envia **uma fonte por vez**. Escolha-a antes de começar: enquanto você está ao vivo, o seletor de fontes fica bloqueado (**Pare a transmissão para trocar de fonte.** no iPhone, **Stop streaming to change the source.** no Android).

Seja qual for a fonte, o seu software vê a **mesma fonte NDI**: você pode passar da tela para um PDF sem mexer no OBS ou no vMix.

## Tela

Tudo o que está na sua tela: apps, jogos, apresentações, com o som dos seus apps.

### No iPhone e no iPad

1. Escolha o bloco **Tela** e toque em **Iniciar**.
2. O menu de transmissão do iOS se abre. Escolha **ScreenShare**.
3. Para enviar também sua voz, ative o **microfone** nesse menu.
4. Toque em **Iniciar Transmissão**. Após uma breve contagem regressiva, tudo o que está na sua tela é enviado.

Agora você pode sair do app e abrir o app que quer mostrar: a tela continua sendo compartilhada. Para parar, volte ao ScreenShare e toque em **Parar**, ou toque no indicador vermelho no topo da tela e encerre a transmissão.

:::caution[Imagem preta em alguns apps]
Apps que protegem seus vídeos (a maioria dos serviços de streaming) enviam uma imagem preta: é a proteção contra cópia deles, não um bug.
:::

### No Android

1. Na barra inferior, escolha **Screen** (Tela).
2. Escolha **Portrait** (retrato) ou **Landscape** (paisagem), conforme a forma como você vai segurar o celular.
3. Toque em **Start Streaming** (iniciar transmissão).
4. Na primeira vez, a tela **Sound of your apps** (som dos seus apps) explica por que o Android precisa da permissão de microfone para capturar o som dos seus apps. Nada é gravado: o som vai direto para o seu receptor. Toque em **Allow** (permitir), ou em **Continue without sound** (continuar sem som) para compartilhar só a imagem.
5. Aceite o pedido de captura de tela do Android.

Uma notificação (**Sharing your screen**) fica visível enquanto você está ao vivo; o botão **Stop** dela encerra a transmissão. O próprio Android também pode interromper a captura, por exemplo pelo indicador na barra de status ou quando você bloqueia o celular.

:::note
Alguns apps não deixam o Android capturar o som ou a imagem deles. Nesse caso, eles ficam mudos ou pretos na transmissão.
:::

## Câmera

A câmera frontal ou traseira, ao vivo em 1080p, com o microfone do celular.

1. Escolha **Câmera** (Android: **Camera**).
2. Escolha **Câmera frontal** ou **Câmera traseira** (Android: **Front camera** ou **Back camera**). No Android, escolha também **Portrait** ou **Landscape**.
3. Escolha **Som ativado** ou **Som desativado** (Android: **Sound on** ou **Sound off**).
4. Toque em **Iniciar câmera** (iPhone/iPad) ou **Start Streaming** (Android). A prévia aparece quando a transmissão começa.

Na primeira vez, o app pede acesso à **câmera** e ao **microfone**. Se você recusar o microfone, ainda pode transmitir sem som; o app mostra **Ativar som** (Android: **Enable sound**) para você permitir depois. Se o acesso à câmera foi recusado, o app mostra **Esta fonte precisa de acesso à câmera. Você pode permitir nos ajustes do app.** com um botão para abrir os ajustes.

:::tip[Precisa de controles de câmera profissionais?]
Para foco e exposição manuais, balanço de branco, zoom e 4K, use o nosso app [NDI Camera](/pt/ndi-camera/).
:::

## Fotos

Uma apresentação de slides que você controla pelo celular.

1. Escolha **Fotos** e depois **Escolher fotos** (Android: **Photos**, depois **Choose photos**) e selecione-as na sua biblioteca ou galeria.
2. Toque em **Iniciar fotos** (iPhone/iPad) ou **Start Streaming** (Android).
3. Use **Anterior** e **Próximo** (Android: **Previous** e **Next**) para trocar de foto. O contador mostra onde você está, por exemplo **Foto 2 / 8**.

Cada foto é enviada em **1920 × 1080**, centralizada sobre um fundo preto (fotos em retrato ganham faixas pretas nas laterais). Use **Trocar fotos** (Android: **Change photos**) para escolher outra seleção.

## PDF

Apresente um PDF como slides: passe as páginas pelo celular e o receptor mostra a página atual em 1080p.

1. Escolha **PDF** e depois **Abrir um PDF** (Android: **Open a PDF**) e selecione o arquivo (app Arquivos, Google Drive…).
2. Toque em **Iniciar PDF** (iPhone/iPad) ou **Start Streaming** (Android).
3. Use **Anterior** e **Próximo** para passar as páginas (**Página 3 / 12**).

Cada página é enviada em **1920 × 1080**, centralizada no quadro (faixas brancas no iPhone e no iPad, faixas pretas no Android). Exporte seus slides em PDF a partir do PowerPoint, Keynote ou Google Slides em **16:9** para preencher o quadro inteiro. Use **Abrir outro PDF** (Android: **Open another PDF**) para trocar de arquivo.

Se aparecer **Não foi possível abrir este PDF (arquivo protegido ou danificado).**, remova a proteção por senha ou exporte o PDF novamente.

## Bom saber

- **No iPhone e no iPad**, Câmera, Fotos e PDF são enviados pelo próprio app: mantenha o ScreenShare **aberto e em primeiro plano**. Só a fonte **Tela** continua funcionando quando você sai do app.
- **No Android**, todas as fontes continuam transmitindo em segundo plano. A notificação mostra o que está sendo enviado (**Sharing your screen**, **Streaming your camera**, **Streaming photos / PDF**) e tem um botão **Stop**.
- A versão grátis adiciona uma marca d’água a todas as fontes. Veja [ScreenShare Pro](/pt/ndi-screenshare/pro/).
