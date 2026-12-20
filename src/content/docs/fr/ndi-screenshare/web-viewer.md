---
title: Web Viewer (Android)
description: Regardez la diffusion de votre téléphone Android dans n'importe quel navigateur ou dans une source Navigateur d'OBS, avec un lien privé. Sans NDI®.
---

:::note[Android uniquement]
Le Web Viewer est disponible dans **NDI ScreenShare pour Android**. Il n'existe pas sur iPhone et iPad : utilisez-y le NDI® ([OBS Studio](/fr/ndi-screenshare/obs/), [vMix et Wirecast](/fr/ndi-screenshare/vmix-wirecast/)).
:::

Le **Web Viewer** affiche votre diffusion dans un navigateur web, en même temps que le NDI. Rien à installer : il fonctionne dans Chrome, Edge, Safari ou Firefox sur un ordinateur, une tablette ou un autre téléphone, et dans une **source Navigateur d'OBS**. Pratique quand le NDI n'est pas disponible, ou pour montrer la diffusion à quelqu'un dans la pièce.

## Votre lien privé

La carte **Web Viewer** de l'app affiche votre lien, par exemple :

```text
http://192.168.1.42:8080/?k=Ab3dEf…
```

- `192.168.1.42` est l'adresse du téléphone sur votre Wi-Fi.
- `8080` est le port du Web Viewer.
- `?k=…` est votre **clé privée**. **Lien privé : seules les personnes qui ont ce lien peuvent regarder.** Sans la clé, le navigateur affiche seulement **Access key required**.

Le lien fonctionne pendant la diffusion. Il reste le même d'une session à l'autre : vous pouvez l'enregistrer dans OBS ou en favori. Si le téléphone change d'adresse sur le réseau (nouveau Wi-Fi, redémarrage de la box), le début du lien change : copiez-le à nouveau.

:::tip[Gardez la clé]
Copiez toujours le lien **complet** avec le bouton **Copier**. Ne supprimez pas la fin `?k=…`.
:::

## Regarder dans un navigateur

1. Sur le téléphone, lancez la diffusion (**Démarrer la diffusion**).
2. Dans la carte **Web Viewer**, touchez **Copier** et envoyez le lien à l'ordinateur (e-mail, messagerie…), ou tapez-le.
3. Ouvrez le lien dans un navigateur, sur un appareil connecté au **même réseau Wi-Fi**.
4. L'image apparaît. Si le navigateur affiche **▶ Click to Play**, cliquez dessus (les navigateurs bloquent parfois la lecture avec le son tant que vous n'avez pas cliqué).

La carte indique combien de spectateurs sont connectés (**1 spectateur connecté**), et le compteur **Spectateurs web** apparaît sous l'aperçu. Jusqu'à **4 spectateurs** peuvent regarder en même temps.

## L'utiliser dans OBS (sans NDI)

1. Sous **Sources**, cliquez sur **+** et choisissez **Navigateur**.
2. Dans **URL**, collez le lien complet.
3. Réglez **Largeur** et **Hauteur** selon la diffusion : **1920 × 1080** en paysage et pour les Photos et le PDF, **1080 × 1920** pour l'écran ou la caméra en portrait.
4. Cochez **Contrôler l'audio via OBS** pour récupérer le son dans OBS.
5. Cliquez sur **OK**.

Le même lien fonctionne dans vMix comme entrée **Web Browser**.

## Créer un nouveau lien

Vous avez donné le lien à quelqu'un et voulez lui couper l'accès ? Arrêtez la diffusion, puis touchez **Nouveau lien** dans la carte Web Viewer. L'ancien lien ne fonctionne plus. (**Nouveau lien** est désactivé pendant la diffusion.) Pensez à mettre à jour l'URL dans OBS.

## Web Viewer ou NDI ?

| | Web Viewer | NDI® |
|---|---|---|
| **À installer sur l'ordinateur** | Rien | DistroAV + NDI Runtime pour OBS ; rien pour vMix, Wirecast |
| **Fonctionne dans** | Tout navigateur, source Navigateur d'OBS, Web Browser de vMix | OBS (avec DistroAV), vMix, Wirecast, NDI Tools… |
| **Réseau** | Plus léger (vidéo compressée) | Demande plus de débit |
| **Délai** | Faible | Le plus faible |
| **Spectateurs** | Jusqu'à 4 | Plusieurs récepteurs NDI |

## Si ça ne marche pas

- **Connectez le téléphone au Wi-Fi pour obtenir le lien du Web Viewer.** Le téléphone n'est pas en Wi-Fi : le Web Viewer ne fonctionne que sur un réseau local.
- **Access key required** : le lien a été tronqué. Copiez à nouveau le lien complet depuis l'app.
- **Disconnected. Reconnecting...** : la diffusion a été arrêtée, ou le téléphone a perdu le Wi-Fi. Relancez la diffusion ; la page se reconnecte toute seule.
- La page ne se charge pas du tout : vérifiez que l'ordinateur est sur le **même Wi-Fi** et que le réseau n'isole pas les appareils (Wi-Fi invités). Voir [Dépannage](/fr/ndi-screenshare/troubleshooting/).
