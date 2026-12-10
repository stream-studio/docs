---
title: Assistir em um navegador
description: Assista à câmera do seu iPhone em qualquer navegador na mesma rede e compartilhe o link.
---

Qualquer dispositivo na mesma rede pode assistir ao seu iPhone em um navegador: um computador, um tablet, outro celular, uma smart TV. Sem app, sem plugin. Isso também funciona sem NDI®.

## Abrir a página

1. No iPhone, toque em **Ao vivo**.
2. No outro dispositivo, abra um navegador (Chrome, Safari, Edge, Firefox…) e acesse o link exibido no app, por exemplo:

   ```
   http://192.168.1.42:8080
   ```

   Você encontra o link no cartão **Conecte seu software** durante a transmissão e, a qualquer momento, em **Definições → Páginas do navegador → Pré-visualização OBS / navegador**.
3. A imagem aparece em tela cheia.

:::note[Captura de tela]
<!-- SCREENSHOT: the browser page showing the iPhone camera full screen -->
Captura de tela em breve.
:::

## O que pode aparecer na página

| Mensagem | Significado |
|---|---|
| **Connecting…** | A página está procurando o iPhone. |
| **Waiting for the live to start…** | O iPhone foi encontrado, mas a transmissão ainda não começou. A imagem aparece sozinha quando você toca em **Ao vivo**. |
| **Camera offline · reconnecting…** | A página não consegue alcançar o iPhone (app fechado, outra rede…). Ela continua tentando. |
| Botão **▶ Play** | Seu navegador bloqueou a reprodução automática com som. Clique em **Play**. |

Você pode abrir a página **antes** de iniciar a transmissão: ela espera e se conecta automaticamente.

## Compartilhar o link

- Em **Definições → Páginas do navegador**, toque no ícone de compartilhar ao lado de **Pré-visualização OBS / navegador** para enviar o link por AirDrop, Mensagens, e-mail…
- O link só funciona para dispositivos na **mesma rede local** que o iPhone. Não é um link público da internet.
- Vários navegadores podem assistir ao mesmo tempo. Cada espectador usa um pouco da banda de upload do iPhone, então limite a poucos.

:::tip[Verifique a recepção]
Durante a transmissão, toque no indicador de rede no topo da tela. A seção **Espectadores no navegador (WebRTC)** mostra o número de espectadores, a latência, a perda de pacotes e o jitter.
:::

## Ocultar o texto para uma exibição limpa

No OBS, a página nunca mostra texto. Em outro navegador (por exemplo, para exibir a câmera em uma TV ou em um videowall), adicione `?clean` ao link para ocultar as mensagens de status:

```
http://192.168.1.42:8080/?clean
```

## Veja também

- Mostrar a página no OBS: [OBS Studio](/pt/ndi-camera/obs/).
- Controlar a câmera a partir de um navegador: [Controle remoto](/pt/ndi-camera/remote-control/).
