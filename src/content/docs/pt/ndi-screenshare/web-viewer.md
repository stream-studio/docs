---
title: Web Viewer (Android)
description: Assista à transmissão do seu celular Android em qualquer navegador ou em uma fonte Navegador do OBS, com um link privado. Sem precisar de NDI®.
---

:::note[Só no Android]
O Web Viewer está disponível no **NDI ScreenShare para Android**. Ele não existe no iPhone e no iPad: lá, use o NDI® ([OBS Studio](/pt/ndi-screenshare/obs/), [vMix e Wirecast](/pt/ndi-screenshare/vmix-wirecast/)).
:::

O **Web Viewer** mostra sua transmissão em um navegador, ao mesmo tempo que o NDI. Nada para instalar: funciona no Chrome, Edge, Safari ou Firefox em um computador, um tablet ou outro celular, e em uma **fonte Navegador do OBS**. É prático quando o NDI não está disponível, ou para mostrar a transmissão a alguém na sala.

## Seu link privado

O cartão **Web Viewer** no app mostra o seu link, por exemplo:

```text
http://192.168.1.42:8080/?k=Ab3dEf…
```

- `192.168.1.42` é o endereço do celular no seu Wi-Fi.
- `8080` é a porta do Web Viewer.
- `?k=…` é a sua **chave privada**. **Private link: only people with this link can watch.** (link privado: só quem tem este link pode assistir). Sem a chave, o navegador mostra apenas **Access key required** (chave de acesso necessária).

O link funciona enquanto você está transmitindo. Ele continua o mesmo de uma sessão para outra, então você pode salvá-lo no OBS ou nos favoritos. Se o celular receber um novo endereço na rede (novo Wi-Fi, roteador reiniciado), o início do link muda: copie-o de novo.

:::tip[Mantenha a chave]
Copie sempre o link **completo** com o botão **Copy** (copiar). Não remova o final `?k=…`.
:::

## Assistir em um navegador

1. No celular, inicie a transmissão (**Start Streaming**).
2. No cartão **Web Viewer**, toque em **Copy** e envie o link para o computador (e-mail, mensagem…), ou digite-o.
3. Abra o link em um navegador, em um dispositivo na **mesma rede Wi-Fi**.
4. A imagem aparece. Se o navegador mostrar **▶ Click to Play**, clique (os navegadores às vezes bloqueiam a reprodução com som até você clicar).

O cartão mostra quantos espectadores estão conectados (**1 viewer connected**), e o contador **Web viewers** aparece abaixo da prévia. Até **4 espectadores** podem assistir ao mesmo tempo.

## Usar no OBS (sem NDI)

1. Em **Fontes**, clique em **+** e escolha **Navegador**.
2. Em **URL**, cole o link completo.
3. Defina **Largura** e **Altura** de acordo com a transmissão: **1920 × 1080** na horizontal e para Fotos e PDF, **1080 × 1920** para a tela ou a câmera em retrato.
4. Marque **Controlar áudio via OBS** para receber o som no OBS.
5. Clique em **OK**.

O mesmo link funciona no vMix como entrada **Web Browser**.

## Criar um novo link

Passou o link para alguém e quer cortar o acesso? Pare a transmissão e toque em **New link** (novo link) no cartão Web Viewer. O link antigo deixa de funcionar. (**New link** fica desativado enquanto você está transmitindo.) Lembre-se de atualizar a URL no OBS.

## Web Viewer ou NDI?

| | Web Viewer | NDI® |
|---|---|---|
| **Instalação no computador** | Nada | DistroAV + NDI Runtime para o OBS; nada para vMix, Wirecast |
| **Funciona em** | Qualquer navegador, fonte Navegador do OBS, Web Browser do vMix | OBS (com DistroAV), vMix, Wirecast, NDI Tools… |
| **Rede** | Mais leve (vídeo comprimido) | Exige mais banda |
| **Atraso** | Baixo | O menor |
| **Espectadores** | Até 4 | Vários receptores NDI |

## Se não funcionar

- **Connect your phone to Wi-Fi to get the Web Viewer link.** O celular não está no Wi-Fi: o Web Viewer só funciona em uma rede local.
- **Access key required**: o link foi cortado. Copie o link completo de novo no app.
- **Disconnected. Reconnecting...**: a transmissão foi interrompida, ou o celular perdeu o Wi-Fi. Inicie a transmissão de novo; a página se reconecta sozinha.
- A página não carrega de jeito nenhum: verifique se o computador está no **mesmo Wi-Fi** e se a rede não isola os dispositivos (Wi-Fi de convidados). Veja [Solução de problemas](/pt/ndi-screenshare/troubleshooting/).
