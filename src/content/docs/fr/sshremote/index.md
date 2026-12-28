---
title: SSH & Telnet Remote
description: "Assistance pour SSH & Telnet Remote sur iPhone, iPad et Mac — ce que fait l'app, gratuit ou Pro, restauration des achats et FAQ."
---

**SSH & Telnet Remote** est un client SSH et Telnet pour iPhone, iPad et Mac, édité par Stream Studio.

## Ce que fait l'app

- Se connecter à vos serveurs en **SSH** avec un mot de passe, une clé (ed25519, ECDSA, RSA, Secure Enclave, clés protégées par phrase secrète) ou une authentification à deux facteurs (keyboard-interactive).
- Vérifier les clés d'hôte des serveurs et vous avertir si une clé change.
- Se connecter à d'anciens équipements en **Telnet**.
- Travailler sur plusieurs sessions à la fois avec des onglets et l'écran partagé, une rangée de touches supplémentaires, des snippets et la redirection de ports.
- Parcourir et transférer des fichiers en **SFTP**.
- Verrouiller l'app avec Face ID ou Touch ID, et synchroniser si vous le souhaitez vos hôtes et snippets avec iCloud.

:::caution[Telnet n'est pas chiffré]
Telnet envoie tout, mots de passe compris, en clair sur le réseau. Ne l'utilisez que sur des réseaux de confiance et préférez SSH dès que l'appareil le permet.
:::

## Gratuit ou Pro

L'app est gratuite à télécharger et à utiliser. La version gratuite comprend :

- jusqu'à **2 hôtes enregistrés** ;
- **1 clé ed25519 générée** ;
- les sessions SSH et Telnet avec le thème par défaut.

**Pro** (abonnement ou achat unique, via l'App Store) débloque :

- les hôtes illimités ;
- la gestion complète des clés : plusieurs clés, import de clés, autres types de clés et clés Secure Enclave ;
- la redirection de ports, les snippets, les thèmes, l'écran partagé et SFTP.

## Restaurer vos achats

Si vous avez déjà acheté Pro (par exemple sur un nouvel appareil ou après une réinstallation), ouvrez **Réglages › À propos › Restaurer les achats**, ou touchez **Restaurer** sur l'écran Pro. Utilisez le même compte Apple que lors de l'achat.

Pour modifier ou résilier un abonnement, passez par les abonnements de votre compte Apple (sur iPhone : **Réglages › votre nom › Abonnements**).

## FAQ

### Mes clés privées sont-elles envoyées quelque part ?

Non. Les clés privées sont créées ou importées sur votre appareil et stockées uniquement dans son **trousseau** (Keychain), éventuellement dans la Secure Enclave. Elles ne sont jamais envoyées à Stream Studio et ne sont jamais synchronisées, pas même avec iCloud.

### Où sont stockés mes mots de passe ?

Les mots de passe des serveurs sont stockés dans le **trousseau** de votre appareil. Ils ne sont jamais envoyés à Stream Studio et ne sont pas synchronisés.

### iCloud est-il obligatoire ?

Non. La synchronisation iCloud est **facultative et désactivée par défaut**. Si vous activez **Réglages › Synchroniser hôtes et snippets avec iCloud**, vos hôtes et snippets sont synchronisés via votre compte iCloud privé. Clés et mots de passe restent sur chaque appareil : sur un autre appareil, les hôtes qui utilisent une clé demandent un mot de passe tant que vous n'y avez pas ajouté de clé.

### Stream Studio voit-il mes serveurs ou mes commandes ?

Non. Les connexions vont directement de votre appareil vers les serveurs que vous ajoutez. Consultez la [politique de confidentialité](/fr/sshremote/privacy/).

## Contact

Questions, bugs ou suggestions : [contactez-nous](https://stream.studio/contact-us/).
