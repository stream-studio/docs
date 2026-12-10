---
title: OBS Studio
description: Mostre seu iPhone no OBS Studio com uma fonte Navegador (recomendado, nada para instalar) ou com NDI®.
---

Há duas formas de levar seu iPhone para o OBS Studio. Recomendamos a **fonte Navegador**: não há nada para instalar e funciona em qualquer rede. Se você precisa do menor atraso ou de uma luz de tally, use o [NDI®](#prefere-ndi).

## Recomendado: fonte Navegador

### Antes de começar

- O iPhone e o computador estão na **mesma rede Wi-Fi** (ou o iPhone usa um adaptador Ethernet USB-C).
- O Stream Studio NDI Camera está **aberto** no iPhone.

### Passos

1. No iPhone, toque em **Ao vivo**. O cartão **Conecte seu software** mostra o seu link, por exemplo `http://192.168.1.42:8080`.
   Você também o encontra a qualquer momento em **Definições → Páginas do navegador → Pré-visualização OBS / navegador**.
2. No OBS, em **Fontes**, clique em **+** e escolha **Navegador**. Dê um nome (por exemplo "iPhone") e clique em **OK**.
3. Em **URL**, cole o link do app.
4. Ajuste **Largura** e **Altura** de acordo com a resolução escolhida no app:

   | Resolução no app | Largura | Altura |
   |---|---|---|
   | 720p (padrão) | 1280 | 720 |
   | 1080p | 1920 | 1080 |
   | 4K | 3840 | 2160 |

   O cartão do app mostra os valores exatos para a sua resolução atual. Se você filma na **vertical**, inverta largura e altura (por exemplo 720 × 1280).
5. Marque **Controlar áudio via OBS** para receber o som do iPhone no OBS.
6. Clique em **OK**. A imagem aparece.

:::note[Captura de tela]
<!-- SCREENSHOT: OBS Browser source properties with URL http://IP:8080, width 1280, height 720 and "Control audio via OBS" ticked -->
Captura de tela em breve.
:::

:::tip[A imagem aparece sozinha]
Você pode adicionar a fonte Navegador **antes** de iniciar a transmissão. O OBS mostra preto até você tocar em **Ao vivo** e então a imagem aparece automaticamente. Se você parar e reiniciar a transmissão, ela volta sozinha. Não é preciso atualizar.
:::

Dentro do OBS, a página **não mostra nenhum texto** sobre a sua imagem (nada de mensagem "Connecting…"): você só vê preto durante a espera e depois a sua câmera.

:::tip[Envie o link para o seu computador]
Ao lado do link no app, toque no ícone de copiar, ou no ícone de compartilhar para enviá-lo por AirDrop, Mensagens ou e-mail.
:::

### Bom saber

- O link continua o mesmo enquanto o seu iPhone mantiver o mesmo endereço na rede. Se o endereço mudar (novo Wi-Fi, roteador reiniciado), atualize a URL nas propriedades da fonte.
- Mantenha o app **aberto e em primeiro plano** no iPhone.
- Se o som não aparecer, confira se **Controlar áudio via OBS** está marcado e se a fonte não está silenciada no **Mixer de áudio**. Veja [Áudio](/pt/ndi-camera/audio/).

## Prefere NDI®?

O NDI é um padrão profissional de vídeo pela rede. No OBS, ele exige um pouco mais de configuração.

**Vantagens**

- O **menor atraso**.
- A **luz de tally**: uma borda vermelha no iPhone quando sua câmera está no ar, verde quando está em pré-visualização. Prático com várias câmeras.
- Ideal para configurações com [várias câmeras](/pt/ndi-camera/multicam/).

**Desvantagens**

- Duas instalações gratuitas no computador: o plugin **DistroAV** e o **NDI Runtime**.
- Uma **rede rápida**: cerca de 45 Mbit/s em 720p, 100 Mbit/s em 1080p e 400 Mbit/s em 4K. Use Wi-Fi 5 GHz ou, melhor ainda, um cabo. Veja [Rede](/pt/ndi-camera/network/).

### Passos

1. No computador, instale o plugin **DistroAV** para OBS e o **NDI Runtime** seguindo o [guia de instalação do DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation). Reinicie o OBS.
   No app, a seção **Prefere NDI®?** do cartão de ajuda tem um botão **Enviar o link de instalação do DistroAV para o meu computador**.
2. No iPhone, toque em **Ao vivo**.
3. No OBS, em **Fontes**, clique em **+** e escolha **NDI™ Source**.
4. Em **Source name**, selecione o seu iPhone, por exemplo « Stream Studio Cam A1B ». Clique em **OK**.

:::note[Captura de tela]
<!-- SCREENSHOT: OBS NDI Source properties with the iPhone selected in "Source name" -->
Captura de tela em breve.
:::

:::tip
O nome exibido no OBS é o **Nome do dispositivo** em **Definições**. Dê um nome claro, como "iPhone – Plano aberto", principalmente se você usa vários iPhones.
:::

Se o iPhone não aparecer na lista, veja [Câmera não encontrada](/pt/ndi-camera/troubleshooting/#câmera-não-encontrada-no-obs-vmix-ou-zoom).
