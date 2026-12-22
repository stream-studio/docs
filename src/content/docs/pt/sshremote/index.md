---
title: SSH & Telnet Remote
description: "Suporte do SSH & Telnet Remote no iPhone, iPad e Mac — o que o app faz, grátis ou Pro, restaurar compras e perguntas frequentes."
---

**SSH & Telnet Remote** é um cliente SSH e Telnet para iPhone, iPad e Mac, publicado pela Stream Studio.

## O que o app faz

- Conectar-se aos seus servidores via **SSH** com senha, chave (ed25519, ECDSA, RSA, Secure Enclave, chaves protegidas por frase secreta) ou verificação em duas etapas (keyboard-interactive).
- Verificar as chaves de host dos servidores e avisar quando uma chave muda.
- Conectar-se a equipamentos mais antigos via **Telnet**.
- Trabalhar em várias sessões ao mesmo tempo com abas e tela dividida, uma linha de teclas extras, snippets e redirecionamento de portas.
- Navegar e transferir arquivos via **SFTP**.
- Bloquear o app com Face ID ou Touch ID e, se quiser, sincronizar seus hosts e snippets com o iCloud.

:::caution[Telnet não é criptografado]
O Telnet envia tudo, incluindo senhas, em texto claro pela rede. Use-o apenas em redes confiáveis e prefira SSH sempre que o equipamento suportar.
:::

## Grátis ou Pro

O app é gratuito para baixar e usar. A versão gratuita inclui:

- até **2 hosts salvos**;
- **1 chave ed25519 gerada**;
- sessões SSH e Telnet com o tema padrão.

O **Pro** (assinatura ou compra única, pela App Store) desbloqueia:

- hosts ilimitados;
- gerenciamento completo de chaves: várias chaves, importação de chaves, outros tipos de chave e chaves na Secure Enclave;
- redirecionamento de portas, snippets, temas, tela dividida e SFTP.

## Restaurar suas compras

Se você já comprou o Pro (por exemplo, em um novo dispositivo ou após reinstalar), abra **Ajustes › Sobre › Restaurar compras**, ou toque em **Restaurar** na tela Pro. Use a mesma Conta Apple da compra.

Para alterar ou cancelar uma assinatura, use as assinaturas da sua Conta Apple (no iPhone: **Ajustes › seu nome › Assinaturas**).

## Perguntas frequentes

### Minhas chaves privadas são enviadas para algum lugar?

Não. As chaves privadas são criadas ou importadas no seu dispositivo e armazenadas apenas nas **Chaves** (Keychain) dele, opcionalmente na Secure Enclave. Elas nunca são enviadas à Stream Studio e nunca são sincronizadas, nem mesmo com o iCloud.

### Onde minhas senhas são armazenadas?

As senhas dos servidores são armazenadas nas **Chaves** (Keychain) do seu dispositivo. Elas nunca são enviadas à Stream Studio e não são sincronizadas.

### O iCloud é obrigatório?

Não. A sincronização com o iCloud é **opcional e desativada por padrão**. Se você ativar **Ajustes › Sincronizar hosts e snippets com o iCloud**, seus hosts e snippets são sincronizados pela sua conta privada do iCloud. Chaves e senhas ficam em cada dispositivo: em outro dispositivo, os hosts que usam uma chave pedem uma senha até você adicionar uma chave nele.

### A Stream Studio vê meus servidores ou comandos?

Não. As conexões vão diretamente do seu dispositivo para os servidores que você adiciona. Veja a [política de privacidade](/pt/sshremote/privacy/).

## Contato

Dúvidas, bugs ou sugestões: [fale conosco](https://stream.studio/contact-us/).
