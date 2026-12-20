---
title: OBS Studio
description: Adicione a tela, a câmera, as fotos ou o PDF do seu celular ao OBS Studio como fonte NDI® com o plugin gratuito DistroAV, ou com o Web Viewer no Android.
---

O OBS Studio não recebe NDI® sozinho: ele precisa do plugin gratuito **DistroAV** (antigo *obs-ndi*) e do **NDI Runtime**. Você os instala uma vez e depois o seu celular aparece no OBS como qualquer outra fonte.

```text
Phone (ScreenShare)  ──Wi-Fi──▶  Router  ──Wi-Fi or cable──▶  Computer (OBS + DistroAV)
```

No Android, você também pode dispensar o NDI e usar o link do [Web Viewer](/pt/ndi-screenshare/web-viewer/) em uma fonte Navegador (veja abaixo).

## 1. Instale o DistroAV e o NDI Runtime

1. Siga o [guia de instalação do DistroAV](https://github.com/DistroAV/DistroAV/wiki/1.-Installation) para o seu sistema (Windows, macOS ou Linux). Ele instala o plugin e explica como obter o **NDI Runtime**.
2. Reinicie o OBS.
3. Confira: ao clicar em **+** em **Fontes**, a lista agora inclui **NDI™ Source**.

:::caution[Firewall do Windows]
Na primeira vez que o OBS receber NDI, o Windows pode perguntar se deve permitir o acesso à rede. Permita em **redes privadas** e verifique se o seu Wi-Fi está configurado como rede **Privada**, e não Pública.
:::

## 2. Inicie o compartilhamento no celular

- **iPhone e iPad**: escolha uma fonte (por exemplo **Tela**) e toque em **Iniciar**, depois em **Iniciar Transmissão** no menu do iOS. Para Câmera, Fotos e PDF, toque em **Iniciar câmera**, **Iniciar fotos** ou **Iniciar PDF**.
- **Android**: escolha uma fonte na barra inferior e toque em **Start Streaming** (iniciar transmissão).

O celular e o computador precisam estar na **mesma rede Wi-Fi**.

## 3. Adicione a fonte NDI no OBS

1. Em **Fontes**, clique em **+** e escolha **NDI™ Source**. Dê um nome (por exemplo "Celular") e clique em **OK**.
2. Em **Source name**, selecione o seu celular:
   - iPhone e iPad: « SEU-DISPOSITIVO (Screenshare) »
   - Android: « SEU-DISPOSITIVO (Android Screen) »
3. Clique em **OK**. A imagem aparece e o app mostra **1** em **Receptores NDI** (Android: **NDI receivers**).

O som (som dos seus apps, microfone) vem junto com a fonte NDI. Verifique se a fonte não está silenciada no **Mixer de áudio** do OBS.

:::tip[Adicione a fonte uma única vez]
Deixe a fonte NDI na sua cena. O OBS não mostra nada enquanto o celular não estiver compartilhando, e a imagem volta assim que você reiniciar, seja qual for a fonte (Tela, Câmera, Fotos ou PDF).
:::

:::tip[Ajuste a imagem]
Clique com o botão direito na fonte e depois em **Transformar → Ajustar à tela**. Uma tela de celular compartilhada em retrato é estreita: coloque-a em um lado da sua cena, ou compartilhe em **Landscape** (paisagem) no Android.
:::

## Sem NDI? O Web Viewer (Android)

No Android, o app também oferece um link privado do **Web Viewer**, por exemplo `http://192.168.1.42:8080/?k=…`. No OBS:

1. Em **Fontes**, clique em **+** e escolha **Navegador**.
2. Em **URL**, cole o link completo copiado do app (com o final `?k=…`).
3. Defina **Largura** 1920 e **Altura** 1080 (ou 1080 × 1920 para uma transmissão em retrato).
4. Marque **Controlar áudio via OBS** para receber o som no OBS.

Veja [Web Viewer](/pt/ndi-screenshare/web-viewer/) para mais detalhes. O Web Viewer não existe no iPhone e no iPad.

## A fonte não aparece na lista?

- O compartilhamento foi iniciado no celular?
- Mesma rede Wi-Fi, sem isolamento de clientes (redes de convidados)?
- Firewall: o OBS está permitido em redes privadas?
- No iPhone e no iPad: a **Rede Local** está permitida para o ScreenShare nos **Ajustes** do iOS?

Lista completa: [Solução de problemas](/pt/ndi-screenshare/troubleshooting/).
