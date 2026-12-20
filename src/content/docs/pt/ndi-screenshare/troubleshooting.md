---
title: Solução de problemas
description: Fonte NDI® não aparece no OBS ou no vMix, atraso e qualidade de imagem, sem som, imagem preta, marca d’água ainda presente após comprar o Pro.
---

## A fonte NDI não aparece

Seu celular não está na lista de fontes NDI® do OBS, vMix ou Wirecast. Verifique estes pontos na ordem.

1. **O compartilhamento foi iniciado?** A fonte só existe enquanto o app está transmitindo: o app mostra **AO VIVO** (iPhone/iPad) ou o cronômetro da transmissão (Android).
2. **Mesma rede?** O celular e o computador precisam estar na **mesma rede Wi-Fi** e na mesma sub-rede. Não um no Wi-Fi principal e o outro em uma rede de convidados, nem o celular nos dados móveis. Um computador ligado por cabo ao **mesmo roteador** funciona.
3. **Wi-Fi de convidados, de hotel, de escritório ou de escola?** Essas redes costumam usar **isolamento de clientes** (ou "isolamento de AP"): os dispositivos não se enxergam. Use outra rede, o seu próprio roteador, ou desative o isolamento nas configurações do roteador.
4. **Rede local permitida? (iPhone e iPad)** Abra **Ajustes → Privacidade e Segurança → Rede Local** no iOS e ative o **ScreenShare**. Sem isso, o computador não enxerga o iPhone.
5. **Firewall no computador?**
   - **Windows**: permita o OBS, o vMix ou as NDI Tools em **redes privadas** quando o Windows perguntar, e configure sua conexão Wi-Fi ou Ethernet como rede **Privada**, e não Pública. Firewalls de antivírus de terceiros também podem bloquear o NDI.
   - **Mac**: em **Ajustes do Sistema → Rede → Firewall**, permita conexões de entrada para o OBS. Em **Ajustes do Sistema → Privacidade e Segurança → Rede Local**, permita o OBS.
6. **VPN?** Desative qualquer VPN no computador e no celular: ela pode esconder a rede local.
7. **OBS: o DistroAV está instalado com o NDI Runtime?** Sem eles, não existe **NDI™ Source** no OBS. Veja [OBS Studio](/pt/ndi-screenshare/obs/).
8. **Reinicie**: pare e reinicie o compartilhamento no app, e reinicie o OBS ou o vMix.

### Descoberta bloqueada na rede (mDNS / Bonjour)

O NDI encontra as fontes automaticamente com o **mDNS** (Bonjour), um protocolo multicast. Alguns roteadores, sistemas mesh ou redes gerenciadas bloqueiam o multicast, e a fonte nunca aparece, mesmo com a rede funcionando.

- Nas configurações do roteador, procure opções como **multicast**, **IGMP snooping** ou **mDNS / Bonjour** e ative-as.
- **Adicione o endereço IP do celular manualmente.** Encontre o endereço IP do celular (Android: ele está no início do link do Web Viewer; iPhone: **Ajustes → Wi-Fi → ⓘ** ao lado da sua rede). Depois:
  - com o **NDI Access Manager** (nas NDI Tools gratuitas), abra **Remote Sources** e adicione o endereço IP do celular;
  - no OBS com DistroAV, adicione o endereço IP na opção de **IPs extras** do plugin (configurações do DistroAV no menu **Ferramentas**) e reinicie o OBS.
- **Android, teste rápido**: abra o link do [Web Viewer](/pt/ndi-screenshare/web-viewer/) no computador. Se a imagem aparecer, a rede está funcionando e o problema é a descoberta NDI ou o firewall.

## Atraso, travamentos ou qualidade ruim

O NDI envia vídeo de alta qualidade e precisa de uma rede rápida e estável.

- Use **Wi-Fi 5 GHz** (ou Wi-Fi 6), perto do roteador. Evite redes 2,4 GHz congestionadas.
- **Ligue o computador ao roteador** com um cabo: assim só o celular usa o Wi-Fi.
- Evite outros tráfegos pesados ao mesmo tempo (downloads, backups na nuvem, videochamadas no mesmo Wi-Fi).
- Mantenha o celular **na tomada** e sem esquentar demais: um celular quente reduz o desempenho.
- **Fotos** e **PDF** enviam uma imagem fixa em 1080p: precisam de muito menos banda do que a tela ou a câmera.
- No Android, o [Web Viewer](/pt/ndi-screenshare/web-viewer/) é mais leve do que o NDI em uma rede fraca.
- No software do computador, ajuste a fonte ao tamanho real: esticar uma tela de celular em retrato para a tela cheia a deixa borrada.

## Sem som

**Tela no iPhone e no iPad**

- O som dos seus apps é enviado automaticamente. Para a sua **voz**, ative o **microfone** no menu de transmissão do iOS (toque em **Iniciar** e depois no botão do microfone) antes de **Iniciar Transmissão**.
- Verifique o volume do app que você está compartilhando, e se o modo silencioso não o está silenciando.

**Tela no Android**

- O Android precisa da permissão de microfone para capturar o som dos seus apps. Se você escolheu **Continue without sound** (continuar sem som), permita o microfone para o NDI ScreenShare em **Configurações → Apps → NDI ScreenShare → Permissões** no Android e reinicie a transmissão.
- Alguns apps não permitem que o som deles seja capturado: eles ficam mudos na transmissão.

**Câmera**

- Verifique se **Som ativado** (Android: **Sound on**) está selecionado. Se o app mostrar **Ativar som** ou **Sem som: o microfone não está autorizado.**, toque nele ou permita o microfone nos ajustes do celular.

**Fotos e PDF** não enviam som.

**No seu software**

- OBS: verifique se a fonte não está silenciada no **Mixer de áudio**. Com o Web Viewer, marque **Controlar áudio via OBS** na fonte Navegador.
- vMix: verifique se o áudio da entrada está ativado.

## Imagem preta

- **Apps que protegem seus vídeos** (a maioria dos serviços de streaming) enviam uma imagem preta: é a proteção contra cópia deles, não um bug.
- **iPhone e iPad**: se o ScreenShare não foi selecionado no menu de transmissão do iOS, nada é enviado. Toque em **Iniciar**, escolha **ScreenShare** e depois **Iniciar Transmissão**.
- **Android**: alguns apps escondem o conteúdo da captura de tela (apps de banco, vídeos protegidos).

## Notificações aparecem na transmissão

Quando você compartilha a tela, tudo o que está nela é enviado, inclusive as notificações. Ative o **Não Perturbe** (ou um modo de Foco) antes de entrar ao vivo.

## A marca d’água continua depois de comprar o Pro

1. Verifique se você está conectado com a mesma **Conta Apple** (iPhone/iPad) ou **Conta do Google** (Android) usada na compra.
2. Restaure sua compra:
   - **iPhone e iPad**: toque no ícone de engrenagem (**Ajustes e ajuda**) e depois em **Restaurar compras**. Você deve ver **Sua compra foi restaurada.**
   - **Android**: abra **Settings** (ajustes) na barra inferior e depois **Purchases → Restore purchases**. Você deve ver **Your Pro purchase has been restored.**
3. Pare e reinicie o compartilhamento.

Se o app disser que nenhuma compra foi encontrada, verifique a conta e se a sua assinatura ainda está ativa. Veja [ScreenShare Pro](/pt/ndi-screenshare/pro/).
