---
title: Réseau
description: L'indicateur réseau, le débit nécessaire selon le mode, des conseils Wi-Fi et l'utilisation d'un adaptateur Ethernet USB-C.
---

Votre image passe par votre réseau local. Un bon réseau, c'est une image fluide ; un réseau saturé, ce sont des images perdues et des saccades.

## L'indicateur réseau

Pendant le live, une **pastille réseau** apparaît à côté du badge **LIVE**. Elle indique :

- **par où le flux sort de l'iPhone** : **Wi-Fi**, **Câble USB-C** ou **Partage de connexion** ;
- le **débit montant** actuel, par exemple **Wi-Fi · 42 Mbit/s**.

Sa couleur vous dit si le réseau suit le rythme de NDI® :

| Couleur | Signification |
|---|---|
| Gris | Pas encore de récepteur NDI : rien à mesurer. |
| Vert | **La connexion suit le flux.** |
| Orange | **La connexion est limite : des images peuvent sauter.** |
| Rouge | **La connexion est saturée : des images sautent.** Baissez la résolution ou utilisez un câble. |

Quand le réseau est saturé, un bandeau rouge apparaît : **Réseau saturé : des images sautent. Passer en 720p**. Touchez-le pour passer en 720p en un geste.

:::note
L'indicateur mesure le flux NDI. Le navigateur et RTSP consomment beaucoup moins de débit et saturent rarement le réseau.
:::

## Détails du réseau

Touchez la pastille pour ouvrir la fiche **Réseau** :

- **Le flux passe par** : Wi-Fi, Câble USB-C ou Partage de connexion.
- **Envoyé** : ce que l'iPhone envoie réellement.
- **Nécessaire pour NDI®** : ce que NDI devrait envoyer. Si **Envoyé** est très en dessous de **Nécessaire pour NDI®**, le réseau ne suit pas.
- **Spectateurs navigateur (WebRTC)** : nombre de **Spectateurs**, **Latence**, **Pertes de paquets** et **Gigue** pour les personnes qui regardent dans un navigateur ou une source Navigateur d'OBS.
- **Résolution** : changez-la directement ici, même pendant le live.
- **Conseils** pour améliorer la connexion.

:::note[Capture d'écran]
<!-- SCREENSHOT: the Network sheet with "The stream goes through: Wi-Fi", Sent, Needed by NDI and the Resolution picker -->
Capture d'écran à venir.
:::

## Quel débit faut-il ?

| Résolution | NDI® (par récepteur) | Navigateur / RTSP |
|---|---|---|
| 720p | environ **45 Mbit/s** | quelques Mbit/s |
| 1080p | environ **100 Mbit/s** | quelques Mbit/s |
| 4K | environ **400 Mbit/s** | quelques Mbit/s |

NDI envoie une image peu compressée et de très haute qualité : c'est pour cela qu'il est rapide et net, mais lourd. **Chaque récepteur NDI** reçoit sa propre copie : deux ordinateurs qui reçoivent l'iPhone en NDI demandent deux fois plus de débit.

Le lien navigateur et RTSP envoient une vidéo H.264 compressée, qui ne demande que quelques Mbit/s.

## Conseils Wi-Fi

- Utilisez le **Wi-Fi 5 GHz** (ou le Wi-Fi 6/6E) plutôt que le 2,4 GHz. Sur beaucoup de box, le réseau 5 GHz a « 5G » ou « 5GHz » dans son nom.
- Restez **près de la box**, sans mur entre les deux.
- **Branchez l'ordinateur à la box avec un câble** : seul l'iPhone est alors en Wi-Fi.
- Évitez les réseaux chargés (d'autres personnes qui diffusent ou téléchargent).
- Si l'image se fige, baissez la résolution à **720p**.

## L'option la plus fiable : un adaptateur Ethernet USB-C

Sur les iPhone équipés d'un port USB-C, branchez un **adaptateur Ethernet USB-C** et reliez-le à votre box ou à votre switch avec un câble. Le flux passe alors par le câble : plus de coupures Wi-Fi, et assez de débit pour le 1080p et la 4K en NDI.

:::tip
Choisissez un adaptateur avec recharge intégrée (un port USB-C pour l'alimentation) afin de recharger l'iPhone pendant les longs lives.
:::

### Comment savoir si NDI passe par le câble

Lancez le live et regardez la pastille réseau : elle affiche **Câble USB-C**. Dans la fiche **Réseau**, **Le flux passe par** indique aussi **Câble USB-C**.

Si elle affiche toujours **Wi-Fi**, désactivez le Wi-Fi de l'iPhone (Centre de contrôle) pour que tout passe par le câble. Les liens affichés dans l'app (`http://IP:8080`, RTSP) utilisent alors l'adresse du câble.

## Partage de connexion

S'il n'y a pas de Wi-Fi, vous pouvez activer le **Partage de connexion** sur l'iPhone et y connecter l'ordinateur. La pastille affiche **Partage de connexion**. Cela convient pour le lien navigateur ou RTSP ; NDI en 1080p ou 4K risque d'être trop lourd.
