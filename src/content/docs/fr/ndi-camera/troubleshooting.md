---
title: Dépannage
description: Solutions aux problèmes courants. Caméra introuvable, image noire, scintillement, chauffe, erreurs RTSP et son.
---

## Caméra introuvable dans OBS, vMix ou Zoom

Votre iPhone n'apparaît pas dans la liste des sources NDI®, ou le lien navigateur ne se charge pas.

1. **Le live est-il lancé ?** Touchez le bouton **Live** sur l'iPhone. NDI et RTSP ne fonctionnent que pendant le live.
2. **L'accès au réseau local est-il autorisé ?** Si l'app affiche **Réseau local bloqué : votre ordinateur ne voit pas cet iPhone. Ouvrir les Réglages**, touchez ce message, puis activez **Réseau local** pour l'app dans les Réglages d'iOS.
3. **Même réseau ?** L'iPhone et l'ordinateur doivent être sur le **même réseau Wi-Fi** (pas l'un sur le réseau 2,4 GHz et l'autre sur un réseau invité séparé, ni en données mobiles).
4. **Wi-Fi invité ou public ?** Les réseaux d'hôtel, de bureau, d'école et les réseaux invités utilisent souvent l'**isolation des clients** : les appareils ne peuvent pas se voir. Utilisez un autre réseau, un routeur personnel ou le partage de connexion de l'iPhone.
5. **VPN ?** Désactivez tout VPN sur l'ordinateur et sur l'iPhone. Un VPN peut masquer le réseau local.
6. **Pare-feu ?** Sur Windows, autorisez OBS, vMix ou les NDI Tools sur les **réseaux privés** quand Windows le demande. Vérifiez que votre Wi-Fi est défini comme réseau **Privé**, et non Public. Sur Mac, vérifiez **Réglages Système → Réseau → Coupe-feu**, et autorisez l'accès au **Réseau local** pour OBS dans **Confidentialité et sécurité**.
7. **Essayez le lien navigateur** : ouvrez `http://IP:8080` sur l'ordinateur. S'il fonctionne, le réseau va bien et le problème vient de NDI (plugin, NDI Runtime ou pare-feu). Sinon, l'ordinateur n'arrive pas du tout à joindre l'iPhone.
8. **Redémarrez** : fermez puis rouvrez l'app, et redémarrez OBS / vMix après avoir installé les outils NDI.

:::tip
Dans OBS avec NDI, vérifiez aussi que **DistroAV** et le **NDI Runtime** sont bien installés tous les deux. Voir [OBS Studio](/fr/ndi-camera/obs/#vous-préférez-ndi-).
:::

## Image noire dans la source Navigateur d'OBS

- **Le live n'est pas lancé.** La source reste noire jusqu'à ce que vous touchiez **Live**, puis l'image apparaît toute seule.
- **Mauvais lien.** Vérifiez l'URL dans les propriétés de la source. Elle doit correspondre exactement à **Réglages → Pages navigateur → Aperçu OBS / navigateur**. L'adresse IP peut changer si l'iPhone se reconnecte au Wi-Fi.
- **L'app est en arrière-plan.** Gardez Stream Studio NDI Camera ouverte sur l'iPhone.
- **Actualisez la source.** Dans les propriétés de la source, cliquez sur **Actualiser le cache de la page actuelle**, ou ouvrez le lien dans un navigateur classique pour voir le message d'état (**Waiting for the live to start…**, **Camera offline · reconnecting…**).

## L'image scintille

Le scintillement ou les bandes qui défilent viennent des éclairages alimentés en 50 ou 60 Hz.

- Réglez les **images par seconde** selon votre réseau électrique : **25 ou 50 fps** dans les pays en 50 Hz (Europe…), **30 ou 60 fps** dans les pays en 60 Hz (Amérique du Nord…).
- En exposition **Manuel**, utilisez une vitesse d'obturation de **1/50 ou 1/100** (50 Hz) ou **1/60 ou 1/120** (60 Hz).

Voir [Réglages de la caméra](/fr/ndi-camera/camera-settings/#images-par-seconde-et-scintillement).

## L'image se fige ou saute des images

- Regardez la pastille réseau. Orange ou rouge signifie que le réseau ne suit pas.
- Baissez la résolution à **720p**, utilisez le **Wi-Fi 5 GHz** ou un **adaptateur Ethernet USB-C**.
- Envisagez le [lien navigateur](/fr/ndi-camera/obs/) plutôt que NDI : il demande beaucoup moins de débit.

Voir [Réseau](/fr/ndi-camera/network/).

## L'iPhone chauffe ou la batterie se vide

Diffuser de la vidéo est exigeant. Quand l'iPhone chauffe trop, l'app affiche **Votre iPhone chauffe : retirez la coque, baissez la luminosité ou placez-le dans un endroit plus frais.** Sous 20 % de batterie (hors charge), elle affiche **Batterie … % : branchez votre iPhone.**

- **Branchez** l'iPhone pour tout live de plus de quelques minutes.
- **Retirez la coque** pour que la chaleur s'évacue.
- Gardez-le à l'abri du soleil direct et loin des projecteurs chauds.
- Baissez la **résolution** (720p) et les **images par seconde** (25 ou 30 fps).
- Désactivez ce dont vous n'avez pas besoin : **Vidéo HDR**, **Stabilisation**, looks gourmands.
- Sur la [page de télécommande](/fr/ndi-camera/remote-control/), **Temp.** indique l'état thermique (OK, Warm, Hot, Critical).

## Caméra interrompue

**Caméra interrompue (appel ou autre app). Le flux reprend automatiquement.** iOS a mis la caméra en pause, par exemple pendant un appel ou quand une autre app a utilisé la caméra. Le flux revient tout seul ensuite.

:::tip
Activez **Ne pas déranger** ou le **mode Avion + Wi-Fi** pendant les lives importants pour éviter les appels.
:::

## RTSP : erreur 503 ou démarrage lent

- RTSP n'est disponible **que pendant le live**. Lancez d'abord le live.
- Juste après le lancement du live, le lecteur peut afficher une erreur comme **503 Service Unavailable** ou mettre quelques secondes avant d'afficher l'image. Attendez quelques secondes et rouvrez le lien.
- Vérifiez le lien : `rtsp://IP:8554/preview`, avec l'IP affichée dans l'app.
- Certains lecteurs mettent plusieurs secondes en mémoire tampon par défaut. Voir [RTSP et VLC](/fr/ndi-camera/rtsp-vlc/) pour une commande ffplay à faible délai.

## Pas de son

- Vérifiez que le **bouton micro** n'est pas rouge (son coupé).
- Vérifiez que l'app a **accès au micro** : **Réglages → Confidentialité et sécurité → Micro** dans iOS.
- Dans le panneau **Audio**, vérifiez le **Microphone** sélectionné, et surveillez le vumètre pendant que vous parlez.
- **Source Navigateur d'OBS** : cochez **Contrôler l'audio via OBS**, et vérifiez que la source n'est pas coupée dans le Mixeur audio.
- **Navigateur** : cliquez sur **▶ Play** s'il apparaît.
- **AirPods** : vérifiez qu'ils sont connectés à l'iPhone, et non à l'ordinateur.

Voir [Audio](/fr/ndi-camera/audio/).

## Toujours bloqué ?

Touchez **Réglages → Support** dans l'app pour nous contacter. Indiquez-nous votre modèle d'iPhone, le logiciel utilisé (OBS, vMix…) et si l'iPhone est en Wi-Fi ou en câble.
