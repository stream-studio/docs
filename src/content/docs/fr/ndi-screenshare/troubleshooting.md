---
title: Dépannage
description: Source NDI® invisible dans OBS ou vMix, retard et qualité d'image, pas de son, image noire, filigrane toujours présent après l'achat de Pro.
---

## La source NDI n'apparaît pas

Votre téléphone n'est pas dans la liste des sources NDI® d'OBS, vMix ou Wirecast. Vérifiez ces points dans l'ordre.

1. **Le partage est-il lancé ?** La source n'existe que pendant la diffusion : l'app affiche **EN DIRECT** (iPhone/iPad) ou le chronomètre de la diffusion (Android).
2. **Même réseau ?** Le téléphone et l'ordinateur doivent être sur le **même réseau Wi-Fi** et le même sous-réseau. Pas l'un sur le Wi-Fi principal et l'autre sur un réseau invités, pas le téléphone en données mobiles. Un ordinateur relié par câble à la **même box ou au même routeur** convient.
3. **Wi-Fi invités, d'hôtel, d'entreprise ou d'école ?** Ces réseaux utilisent souvent l'**isolation des clients** (ou « isolation AP ») : les appareils ne se voient pas entre eux. Utilisez un autre réseau, votre propre routeur, ou désactivez l'isolation dans les réglages du routeur.
4. **Réseau local autorisé ? (iPhone et iPad)** Ouvrez **Réglages → Confidentialité et sécurité → Réseau local** dans iOS et activez **ScreenShare**. Sans cela, l'ordinateur ne voit pas l'iPhone.
5. **Pare-feu sur l'ordinateur ?**
   - **Windows** : autorisez OBS, vMix ou les NDI Tools sur les **réseaux privés** quand Windows le demande, et définissez votre connexion Wi-Fi ou Ethernet comme réseau **Privé**, et non Public. Le pare-feu d'un antivirus tiers peut aussi bloquer le NDI.
   - **Mac** : dans **Réglages Système → Réseau → Coupe-feu**, autorisez les connexions entrantes pour OBS. Dans **Réglages Système → Confidentialité et sécurité → Réseau local**, autorisez OBS.
6. **VPN ?** Désactivez tout VPN sur l'ordinateur et sur le téléphone : il peut masquer le réseau local.
7. **OBS : DistroAV est-il installé avec le NDI Runtime ?** Sans eux, il n'y a pas de **NDI™ Source** dans OBS. Voir [OBS Studio](/fr/ndi-screenshare/obs/).
8. **Redémarrez** : arrêtez puis relancez le partage dans l'app, et redémarrez OBS ou vMix.

### Découverte bloquée sur le réseau (mDNS / Bonjour)

Le NDI trouve les sources automatiquement grâce au **mDNS** (Bonjour), un protocole multicast. Certains routeurs, systèmes mesh ou réseaux d'entreprise bloquent le multicast : la source n'apparaît jamais alors que le réseau fonctionne.

- Dans les réglages du routeur, cherchez des options comme **multicast**, **IGMP snooping** ou **mDNS / Bonjour** et autorisez-les.
- **Ajoutez l'adresse IP du téléphone à la main.** Trouvez l'adresse IP du téléphone (Android : c'est le début du lien du Web Viewer ; iPhone : **Réglages → Wi-Fi → ⓘ** à côté de votre réseau). Puis :
  - avec **NDI Access Manager** (dans les NDI Tools gratuits), ouvrez **Remote Sources** et ajoutez l'adresse IP du téléphone ;
  - dans OBS avec DistroAV, ajoutez l'adresse IP dans le réglage **extra IPs** du plugin (réglages DistroAV dans le menu **Outils**), puis redémarrez OBS.
- **Android, test rapide** : ouvrez le lien du [Web Viewer](/fr/ndi-screenshare/web-viewer/) sur l'ordinateur. Si l'image apparaît, le réseau fonctionne et le problème vient de la découverte NDI ou du pare-feu.

## Retard, saccades ou qualité médiocre

Le NDI envoie une vidéo de haute qualité et demande un réseau rapide et stable.

- Utilisez un **Wi-Fi 5 GHz** (ou Wi-Fi 6), près du routeur. Évitez les réseaux 2,4 GHz encombrés.
- **Branchez l'ordinateur à la box** avec un câble : seul le téléphone utilise alors le Wi-Fi.
- Évitez les autres gros transferts en même temps (téléchargements, sauvegardes cloud, visios sur le même Wi-Fi).
- Gardez le téléphone **branché** et pas trop chaud : un téléphone chaud réduit ses performances.
- Les **Photos** et le **PDF** envoient une image fixe en 1080p : ils demandent bien moins de débit que l'écran ou la caméra.
- Sur Android, le [Web Viewer](/fr/ndi-screenshare/web-viewer/) est plus léger que le NDI sur un réseau faible.
- Dans le logiciel de l'ordinateur, affichez la source à sa taille réelle : étirer un écran de téléphone en portrait sur tout l'écran le rend flou.

## Pas de son

**Écran sur iPhone et iPad**

- Le son de vos apps est envoyé automatiquement. Pour votre **voix**, activez le **micro** dans le menu de diffusion d'iOS (touchez **Démarrer**, puis le bouton du micro) avant **Démarrer la diffusion**.
- Vérifiez le volume de l'app que vous partagez, et que le mode silencieux ne la coupe pas.

**Écran sur Android**

- Android exige l'autorisation du micro pour capter le son de vos apps. Si vous avez choisi **Continuer sans le son**, autorisez le micro pour NDI ScreenShare dans **Paramètres → Applications → NDI ScreenShare → Autorisations** d'Android, puis relancez la diffusion.
- Certaines apps n'autorisent pas la capture de leur son : elles restent muettes dans la diffusion.

**Caméra**

- Vérifiez que **Son activé** est sélectionné. Si l'app affiche **Activer le son** ou **Pas de son : le micro n'est pas autorisé.**, touchez-le ou autorisez le micro dans les réglages du téléphone.

Les **Photos** et le **PDF** n'envoient pas de son.

**Dans votre logiciel**

- OBS : vérifiez que la source n'est pas coupée dans le **Mélangeur audio**. Avec le Web Viewer, cochez **Contrôler l'audio via OBS** dans la source Navigateur.
- vMix : vérifiez que l'audio de l'entrée est activé.

## Image noire

- **Les apps qui protègent leurs vidéos** (la plupart des services de streaming) envoient une image noire : c'est leur protection anticopie, pas un bug.
- **iPhone et iPad** : si ScreenShare n'a pas été choisi dans le menu de diffusion d'iOS, rien n'est envoyé. Touchez **Démarrer**, choisissez **ScreenShare**, puis **Démarrer la diffusion**.
- **Android** : certaines apps masquent leur contenu à la capture d'écran (apps bancaires, vidéos protégées).

## Des notifications apparaissent dans la diffusion

Quand vous partagez l'écran, tout ce qui s'y affiche est envoyé, notifications comprises. Activez **Ne pas déranger** (ou un mode de concentration) avant de passer en direct.

## Le filigrane est toujours là après l'achat de Pro

1. Vérifiez que vous êtes connecté avec le même **compte Apple** (iPhone/iPad) ou **compte Google** (Android) que pour l'achat.
2. Restaurez votre achat :
   - **iPhone et iPad** : touchez l'icône en forme de roue dentée (**Réglages et aide**), puis **Restaurer les achats**. Vous devez voir **Votre achat a été restauré.**
   - **Android** : ouvrez **Réglages** dans la barre du bas, puis **Achats → Restaurer les achats**. Vous devez voir **Votre achat Pro a été restauré.**
3. Arrêtez puis relancez le partage.

Si l'app indique qu'aucun achat n'a été trouvé, vérifiez le compte, et que votre abonnement est toujours actif. Voir [ScreenShare Pro](/fr/ndi-screenshare/pro/).
