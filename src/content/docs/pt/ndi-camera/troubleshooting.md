---
title: Solução de problemas
description: Soluções para os problemas mais comuns. Câmera não encontrada, imagem preta, cintilação, aquecimento, erros de RTSP e som.
---

## Câmera não encontrada no OBS, vMix ou Zoom

Seu iPhone não aparece na lista de fontes NDI®, ou o link de navegador não carrega.

1. **A transmissão está ativa?** Toque em **Ao vivo** no iPhone. O NDI e o RTSP só funcionam durante a transmissão.
2. **O acesso à rede local está permitido?** Se o app mostrar **Rede local bloqueada: seu computador não vê este iPhone. Abrir Ajustes**, toque nessa mensagem e ative **Rede Local** para o app nos Ajustes do iOS.
3. **Mesma rede?** O iPhone e o computador precisam estar na **mesma rede Wi-Fi** (não um na rede de 2,4 GHz e o outro em uma rede de convidados separada, nem nos dados móveis).
4. **Wi-Fi de convidados ou público?** Redes de hotel, escritório, escola e de convidados costumam usar **isolamento de clientes**: os dispositivos não se enxergam. Use outra rede, um roteador próprio ou o acesso pessoal do iPhone.
5. **VPN?** Desative qualquer VPN no computador e no iPhone. Uma VPN pode esconder a rede local.
6. **Firewall?** No Windows, permita o OBS, o vMix ou as NDI Tools em **redes privadas** quando o Windows perguntar. Verifique se o seu Wi-Fi está configurado como rede **Privada**, e não Pública. No Mac, confira **Ajustes do Sistema → Rede → Firewall** e permita o acesso à **Rede Local** para o OBS em **Privacidade e Segurança**.
7. **Teste o link de navegador**: abra `http://IP:8080` no computador. Se funcionar, a rede está ok e o problema está no NDI (plugin, NDI Runtime ou firewall). Se não funcionar, o computador não consegue alcançar o iPhone.
8. **Reinicie**: feche e reabra o app, e reinicie o OBS / vMix depois de instalar as ferramentas NDI.

:::tip
No OBS com NDI, confira também se o **DistroAV** e o **NDI Runtime** estão instalados. Veja [OBS Studio](/pt/ndi-camera/obs/#prefere-ndi).
:::

## Imagem preta na fonte Navegador do OBS

- **A transmissão não começou.** A fonte fica preta até você tocar em **Ao vivo** e então a imagem aparece sozinha.
- **Link errado.** Confira a URL nas propriedades da fonte. Ela precisa ser exatamente igual à de **Definições → Páginas do navegador → Pré-visualização OBS / navegador**. O endereço IP pode mudar se o iPhone se reconectar ao Wi-Fi.
- **O app está em segundo plano.** Mantenha o Stream Studio NDI Camera aberto no iPhone.
- **Atualize a fonte.** Nas propriedades da fonte, clique em **Atualizar cache da página atual**, ou abra o link em um navegador comum para ver a mensagem de status (**Waiting for the live to start…**, **Camera offline · reconnecting…**).

## A imagem cintila

A cintilação ou faixas que passam pela imagem vêm de lâmpadas alimentadas a 50 ou 60 Hz.

- Ajuste a **taxa de quadros** de acordo com a rede elétrica: **25 ou 50 fps** em países de 50 Hz (Europa…), **30 ou 60 fps** em países de 60 Hz (América do Norte, Brasil…).
- Com exposição **Manual**, use uma velocidade de obturador de **1/50 ou 1/100** (50 Hz) ou **1/60 ou 1/120** (60 Hz).

Veja [Configurações da câmera](/pt/ndi-camera/camera-settings/#taxa-de-fotogramas-e-cintilação).

## A imagem trava ou perde quadros

- Olhe o indicador de rede. Laranja ou vermelho significa que a rede não está dando conta.
- Reduza a resolução para **720p**, use **Wi-Fi 5 GHz** ou um **adaptador Ethernet USB-C**.
- Considere o [link de navegador](/pt/ndi-camera/obs/) em vez do NDI: ele precisa de muito menos banda.

Veja [Rede](/pt/ndi-camera/network/).

## O iPhone esquenta ou a bateria acaba

Transmitir vídeo é exigente. Quando o iPhone esquenta demais, o app mostra **Seu iPhone está esquentando: tire a capa, diminua o brilho ou leve-o a um lugar mais fresco.** Abaixo de 20 % de bateria (fora do carregador), ele mostra **Bateria …%: conecte seu iPhone.**

- **Deixe o iPhone na tomada** em qualquer transmissão de mais de alguns minutos.
- **Tire a capa** para o calor escapar.
- Mantenha-o longe do sol direto e de luzes quentes.
- Reduza a **resolução** (720p) e a **taxa de quadros** (25 ou 30 fps).
- Desative o que você não precisa: **Vídeo HDR**, **Estabilização**, visuais pesados.
- Na [página de controle remoto](/pt/ndi-camera/remote-control/), **Temp.** mostra o estado de temperatura (OK, Warm, Hot, Critical).

## Câmera interrompida

**Câmera interrompida (chamada ou outro app). A transmissão volta automaticamente.** O iOS pausou a câmera, por exemplo durante uma ligação ou quando outro app usou a câmera. A transmissão volta sozinha logo depois.

:::tip
Ative o **Não Perturbe** ou o **Modo Avião + Wi-Fi** durante transmissões importantes para evitar ligações.
:::

## RTSP: erro 503 ou início lento

- O RTSP só está disponível **durante a transmissão**. Inicie a transmissão primeiro.
- Logo depois de iniciar a transmissão, o player pode mostrar um erro como **503 Service Unavailable** ou levar alguns segundos até a imagem aparecer. Espere alguns segundos e abra o link de novo.
- Confira o link: `rtsp://IP:8554/preview`, com o IP exibido no app.
- Alguns players fazem buffer de vários segundos por padrão. Veja [RTSP e VLC](/pt/ndi-camera/rtsp-vlc/) para um comando ffplay de baixo atraso.

## Sem som

- Verifique se o **botão do microfone** não está vermelho (silenciado).
- Verifique se o app tem **acesso ao microfone**: no iOS, **Ajustes → Privacidade e Segurança → Microfone**.
- No painel **Áudio**, confira o **Microphone** selecionado e observe o medidor de nível enquanto você fala.
- **Fonte Navegador do OBS**: marque **Controlar áudio via OBS** e verifique se a fonte não está silenciada no Mixer de áudio.
- **Navegador**: clique em **▶ Play** se ele aparecer.
- **AirPods**: verifique se estão conectados ao iPhone, e não ao computador.

Veja [Áudio](/pt/ndi-camera/audio/).

## Ainda com problemas?

Toque em **Definições → Suporte** no app para falar com a gente. Informe o modelo do seu iPhone, o software que você usa (OBS, vMix…) e se o iPhone está no Wi-Fi ou no cabo.
