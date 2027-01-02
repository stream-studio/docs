# -*- coding: utf-8 -*-
"""YouTube videos: title, description, chapters, teleprompter script (FR + EN) per tutorial.
Chapter times are targets for the edit: adjust after the cut."""

YT = {}

YT["nc-obs"] = {
 "fr": dict(
  title="iPhone ou Android comme caméra sans fil dans OBS (NDI, DistroAV) – tuto 2027",
  chapters=["00:00 Le résultat", "00:15 Ce qu'il faut (réseau 5 GHz)", "00:35 Installer DistroAV + NDI Runtime",
            "01:20 Régler le téléphone (nom, 720p, 25/30 i/s)", "01:50 Lancer le live", "02:05 Ajouter la NDI Source dans OBS",
            "02:40 Son et synchro", "03:00 Si la caméra n'apparaît pas", "03:30 Conclusion"],
  description="""Transformez votre iPhone ou votre téléphone Android en caméra sans fil pour OBS Studio, en NDI, sans câble ni carte d'acquisition. Dans ce tuto : installer le plugin gratuit DistroAV et le NDI Runtime, régler Stream Studio NDI Camera (nom, 720p, images par seconde), ajouter la NDI Source dans OBS, récupérer le son, et régler les problèmes de caméra invisible ou d'image saccadée.

Guide écrit avec captures : https://docs.stream.studio/fr/ndi-camera/tutorial-obs/
Installer DistroAV : https://github.com/DistroAV/DistroAV/wiki/1.-Installation
NDI Camera sur l'App Store et Google Play : [liens à ajouter]

NDI® est une marque déposée de Vizrt NDI AB. OBS Studio est un logiciel libre indépendant.""",
  script="""Votre téléphone peut devenir une vraie caméra pour OBS. Sans câble, sans carte d'acquisition, avec un délai quasi nul. Je vous montre comment en trois minutes.

Il vous faut l'application Stream Studio NDI Camera, sur iPhone ou sur Android, et un ordinateur avec OBS Studio. Les deux doivent être sur le même réseau Wi-Fi, idéalement en 5 gigahertz. Évitez les réseaux invités : les appareils ne s'y voient pas.

Première étape, une seule fois : OBS ne reçoit pas le NDI tout seul. On installe le plugin gratuit DistroAV et le NDI Runtime. Sur Windows, l'installateur ou une commande winget. Sur Mac, le paquet d'installation. Le lien est dans la description. Ensuite, on redémarre OBS. Pour vérifier, je clique sur le plus, sous Sources : « NDI Source » est bien là.

Deuxième étape, sur le téléphone. Dans les réglages de l'app, je donne un nom clair à ma caméra, par exemple « iPhone, caméra 1 ». C'est ce nom qu'OBS va afficher. Je choisis la résolution 720p pour commencer, et 25 images par seconde, parce qu'en Europe, c'est ce qui évite le scintillement des lampes.

Je lance le live. Le badge affiche LIVE et le nom de ma caméra.

Troisième étape, dans OBS. Plus, NDI Source, je lui donne un nom, OK. Dans la liste « Source name », je cherche le nom de ma caméra entre parenthèses… et voilà l'image. Clic droit, « Transform », « Fit to screen ». Sur le téléphone, le badge indique « 1 connecté ».

Le son arrive avec l'image : il est déjà dans le mixeur audio. S'il est décalé, les « Advanced Audio Properties » permettent de le recaler.

Si votre téléphone n'apparaît pas dans la liste : vérifiez que le live est lancé, que vous êtes sur le même Wi-Fi, et sur iPhone, que l'accès au réseau local est autorisé. Sur Windows, autorisez OBS sur les réseaux privés. Astuce : ouvrez l'adresse du téléphone, deux-points 8080, dans un navigateur. Si la page s'affiche, le réseau fonctionne, et c'est la découverte NDI qui est bloquée.

Et si l'image saccade : passez en 720p, rapprochez-vous de la box, ou branchez un adaptateur Ethernet USB-C.

Voilà, votre téléphone est une caméra NDI dans OBS. Le guide complet avec les captures est en description. Abonnez-vous pour le tuto vMix, et dites-moi en commentaire quel logiciel vous utilisez."""),
 "en": dict(
  title="Use your iPhone or Android phone as a wireless NDI camera in OBS (DistroAV) – 2027 tutorial",
  chapters=["00:00 The result", "00:15 What you need (5 GHz network)", "00:35 Install DistroAV + NDI Runtime",
            "01:20 Set up the phone (name, 720p, fps)", "01:50 Start the live", "02:05 Add the NDI Source in OBS",
            "02:40 Sound and sync", "03:00 Camera not showing up?", "03:30 Wrap-up"],
  description="""Turn your iPhone or Android phone into a wireless camera for OBS Studio over NDI, with no cable and no capture card. In this tutorial: install the free DistroAV plugin and the NDI Runtime, set up Stream Studio NDI Camera (name, 720p, frame rate), add the NDI Source in OBS, get the sound, and fix a missing camera or a stuttering picture.

Written guide with screenshots: https://docs.stream.studio/en/ndi-camera/tutorial-obs/
Install DistroAV: https://github.com/DistroAV/DistroAV/wiki/1.-Installation
NDI Camera on the App Store and Google Play: [links to add]

NDI® is a registered trademark of Vizrt NDI AB. OBS Studio is independent free software.""",
  script="""Your phone can be a real camera for OBS. No cable, no capture card, almost no delay. Let me show you how in three minutes.

You need the Stream Studio NDI Camera app, on iPhone or Android, and a computer with OBS Studio. Both must be on the same Wi-Fi network, ideally 5 gigahertz. Avoid guest networks: devices can't see each other there.

Step one, only once: OBS doesn't receive NDI on its own. We install the free DistroAV plugin and the NDI Runtime. On Windows, use the installer or a winget command. On Mac, the installer package. The link is in the description. Then restart OBS. To check, I click plus under Sources: "NDI Source" is there.

Step two, on the phone. In the app's settings, I give my camera a clear name, like "iPhone, cam one". That's the name OBS will show. I pick 720p to start, and 30 frames per second. If you're in a 50 hertz country, like in Europe, pick 25 to avoid flickering lights.

I start the live. The badge shows LIVE and my camera name.

Step three, in OBS. Plus, NDI Source, give it a name, OK. In the "Source name" list, I look for my camera name in brackets… and there's the picture. Right-click, Transform, Fit to screen. On the phone, the badge says "1 connected".

The sound comes with the picture: it's already in the audio mixer. If it's out of sync, Advanced Audio Properties let you shift it.

If your phone isn't in the list: check that the live is on, that you're on the same Wi-Fi, and on iPhone, that local network access is allowed. On Windows, allow OBS on private networks. Pro tip: open the phone's address, colon 8080, in a browser. If the page loads, your network is fine, and it's NDI discovery that's blocked.

And if the picture stutters: switch to 720p, move closer to the router, or plug in a USB-C Ethernet adapter.

That's it: your phone is an NDI camera in OBS. The full guide with screenshots is in the description. Subscribe for the vMix tutorial, and tell me in the comments which software you use."""),
}

YT["nc-vmix"] = {
 "fr": dict(
  title="Votre téléphone comme caméra NDI dans vMix (avec tally) – iPhone et Android",
  chapters=["00:00 Le résultat avec tally", "00:15 Prérequis (même réseau)", "00:30 Régler le téléphone",
            "00:55 Lancer le live", "01:05 Add Input → NDI / Desktop Capture", "01:40 Tally rouge et vert",
            "02:10 Son et réglages de l'input", "02:35 Dépannage", "03:00 Conclusion"],
  description="""Ajoutez votre iPhone ou votre téléphone Android comme caméra NDI dans vMix, sans rien installer sur le PC, avec le tally rouge et vert sur le téléphone. Dans ce tuto : réglages de Stream Studio NDI Camera, Add Input → NDI / Desktop Capture, tally, son, Low Bandwidth Mode et Increase Buffer Size, et que faire si la caméra n'apparaît pas.

Guide écrit avec captures : https://docs.stream.studio/fr/ndi-camera/tutorial-vmix/
NDI Camera sur l'App Store et Google Play : [liens à ajouter]

NDI® est une marque déposée de Vizrt NDI AB. vMix est une marque de StudioCoast Pty Ltd.""",
  script="""Regardez le bord de l'écran du téléphone : rouge, je suis à l'antenne. Vert, je suis en preview. C'est le tally, et vous l'avez gratuitement avec votre téléphone et vMix. On le met en place.

Ce qu'il faut : l'application Stream Studio NDI Camera, sur iPhone ou Android, et un PC avec vMix. Bonne nouvelle : le NDI est intégré à vMix, il n'y a rien à installer. Le téléphone et le PC doivent juste être sur le même réseau. Idéalement du Wi-Fi 5 gigahertz, ou le PC branché en câble sur la box.

Sur le téléphone, dans les réglages, je donne un nom à la caméra : « Cam 1, animateur ». C'est ce nom que vMix affichera. Je choisis 720p, et la même cadence que mon projet vMix, ici 25 images par seconde.

Je lance le live. Le badge passe en LIVE.

Dans vMix, en bas à gauche : Add Input. Onglet « NDI / Desktop Capture ». Les sources du réseau apparaissent toutes seules, avec une vignette. Je clique sur mon téléphone, OK. L'input arrive, avec l'image et le son.

Maintenant, le tally. Je mets l'input en preview : bordure verte sur le téléphone. Je l'envoie au programme : bordure rouge, et « À l'antenne » dans le badge. La personne filmée sait exactement quand elle est en direct. Avec plusieurs téléphones, c'est une vraie régie multicam.

Pour le son : il arrive avec l'input, vérifiez juste qu'il est activé dans le mixeur audio de vMix. Si le niveau est trop fort, il y a une atténuation de moins 20 décibels dans les réglages audio de l'input. Et si votre Wi-Fi est instable, l'option « Increase Buffer Size » lisse l'image, au prix d'environ cinq images de délai.

Si le téléphone n'apparaît pas : le live est-il lancé ? Même réseau, sans Wi-Fi invité ni VPN ? Sur iPhone, l'accès au réseau local doit être autorisé. Et dans Windows, vMix doit être autorisé sur les réseaux privés, avec votre réseau réglé en « Privé ».

Voilà : votre téléphone est une caméra NDI dans vMix, avec tally. Le guide écrit est en description. Dites-moi en commentaire combien de caméras vous voulez brancher, et abonnez-vous pour la suite."""),
 "en": dict(
  title="Your phone as an NDI camera in vMix (with tally) – iPhone and Android",
  chapters=["00:00 The result, with tally", "00:15 What you need (same network)", "00:30 Set up the phone",
            "00:55 Start the live", "01:05 Add Input → NDI / Desktop Capture", "01:40 Red and green tally",
            "02:10 Sound and input settings", "02:35 Troubleshooting", "03:00 Wrap-up"],
  description="""Add your iPhone or Android phone as an NDI camera in vMix, with nothing to install on the PC, and get the red and green tally light on the phone. In this tutorial: Stream Studio NDI Camera settings, Add Input → NDI / Desktop Capture, tally, sound, Low Bandwidth Mode and Increase Buffer Size, and what to do if the camera doesn't show up.

Written guide with screenshots: https://docs.stream.studio/en/ndi-camera/tutorial-vmix/
NDI Camera on the App Store and Google Play: [links to add]

NDI® is a registered trademark of Vizrt NDI AB. vMix is a trademark of StudioCoast Pty Ltd.""",
  script="""Look at the edge of the phone screen: red, I'm on air. Green, I'm in preview. That's tally, and you get it for free with your phone and vMix. Let's set it up.

What you need: the Stream Studio NDI Camera app, on iPhone or Android, and a PC with vMix. Good news: NDI is built into vMix, so there's nothing to install. The phone and the PC just need to be on the same network. Ideally 5 gigahertz Wi-Fi, or the PC wired to the router.

On the phone, in the settings, I name the camera: "Cam 1, host". That's the name vMix will show. I pick 720p, and the same frame rate as my vMix project, here 30 frames per second.

I start the live. The badge switches to LIVE.

In vMix, bottom left: Add Input. The "NDI / Desktop Capture" tab. Sources on the network show up by themselves, with a thumbnail. I click my phone, OK. The input arrives, with picture and sound.

Now, tally. I put the input in preview: green border on the phone. I send it to program: red border, and "On air" in the badge. The person on camera knows exactly when they're live. With several phones, that's a real multi-camera control room.

Sound: it comes with the input, just check that it's on in the vMix audio mixer. If the level is too hot, there's a minus 20 decibel pad in the input's audio settings. And if your Wi-Fi is unstable, the "Increase Buffer Size" option smooths the picture, at the cost of about five frames of delay.

If the phone doesn't show up: is the live on? Same network, no guest Wi-Fi, no VPN? On iPhone, local network access must be allowed. And in Windows, vMix must be allowed on private networks, with your network set to "Private".

That's it: your phone is an NDI camera in vMix, with tally. The written guide is in the description. Tell me in the comments how many cameras you want to connect, and subscribe for what's next."""),
}

YT["ss-obs"] = {
 "fr": dict(
  title="Partager l'écran de son téléphone dans OBS sans câble (NDI) – iPhone, iPad, Android",
  chapters=["00:00 Le résultat", "00:15 Ce qu'il faut", "00:30 Installer DistroAV + NDI Runtime",
            "01:05 Lancer le partage (iPhone / Android)", "01:45 Ajouter la NDI Source", "02:15 Placer l'écran dans la scène",
            "02:40 Son, Ne pas déranger", "02:55 Dépannage", "03:20 Conclusion"],
  description="""Affichez l'écran de votre iPhone, iPad ou téléphone Android dans OBS Studio, en Wi-Fi, sans câble ni carte d'acquisition, grâce au NDI. Dans ce tuto : installer DistroAV et le NDI Runtime, lancer le partage avec ScreenShare (iPhone, iPad) ou NDI ScreenShare (Android), ajouter la NDI Source, placer l'écran en portrait dans la scène, récupérer le son. Marche aussi avec la caméra, des photos ou un PDF.

Guide écrit avec captures : https://docs.stream.studio/fr/ndi-screenshare/tutorial-obs/
Installer DistroAV : https://github.com/DistroAV/DistroAV/wiki/1.-Installation
ScreenShare sur l'App Store et Google Play : [liens à ajouter]

NDI® est une marque déposée de Vizrt NDI AB. OBS Studio est un logiciel libre indépendant.""",
  script="""Vous voulez montrer une appli, un jeu mobile ou une présentation dans votre live OBS ? Pas besoin de câble ni de carte d'acquisition : votre téléphone envoie son écran en Wi-Fi. Voici comment.

Il vous faut ScreenShare sur iPhone ou iPad, ou NDI ScreenShare sur Android, et OBS Studio sur l'ordinateur. Les deux sur le même Wi-Fi, idéalement en 5 gigahertz.

Première étape, une seule fois : OBS a besoin du plugin gratuit DistroAV et du NDI Runtime. Installateur sur Windows, paquet sur Mac, le lien est en description. On redémarre OBS, et dans le menu plus des sources, « NDI Source » apparaît.

Deuxième étape, sur le téléphone. D'abord, activez « Ne pas déranger » : tout ce qui s'affiche à l'écran est envoyé, notifications comprises. Sur iPhone, je choisis la tuile Écran, je touche Démarrer. Dans la feuille d'iOS, je sélectionne ScreenShare, j'active le micro si je veux envoyer ma voix, et je touche « Démarrer la diffusion ». Sur Android, je choisis Écran, portrait ou paysage, puis « Démarrer la diffusion ». La première fois, j'autorise le son des apps et la capture d'écran.

Troisième étape, dans OBS. Plus, NDI Source, un nom, OK. Dans « Source name », je choisis mon téléphone : entre parenthèses, « Screenshare » sur iPhone, « Android Screen » sur Android. Et voilà mon écran.

Un écran en portrait est étroit : je le place sur le côté de la scène, à sa taille réelle pour qu'il reste net. Sur Android, je peux aussi partager en paysage.

Le son de mes apps arrive avec l'image, directement dans le mixeur audio. Et l'app m'indique « 1 » récepteur NDI.

Le meilleur : c'est toujours la même source NDI. Je passe de l'écran à la caméra, à des photos ou à un PDF, et OBS suit, sans rien toucher.

Si la source n'apparaît pas : partage lancé, même Wi-Fi, pas de réseau invité ni de VPN, réseau local autorisé sur iPhone, et OBS autorisé dans le pare-feu.

Le guide écrit est en description. Abonnez-vous pour la version vMix, et dites-moi ce que vous allez partager."""),
 "en": dict(
  title="Share your phone screen in OBS without cables (NDI) – iPhone, iPad, Android",
  chapters=["00:00 The result", "00:15 What you need", "00:30 Install DistroAV + NDI Runtime",
            "01:05 Start sharing (iPhone / Android)", "01:45 Add the NDI Source", "02:15 Place the screen in the scene",
            "02:40 Sound, Do Not Disturb", "02:55 Troubleshooting", "03:20 Wrap-up"],
  description="""Show your iPhone, iPad or Android screen in OBS Studio over Wi-Fi, with no cable and no capture card, using NDI. In this tutorial: install DistroAV and the NDI Runtime, start sharing with ScreenShare (iPhone, iPad) or NDI ScreenShare (Android), add the NDI Source, place a portrait screen in your scene, and get the sound. Also works with the camera, photos or a PDF.

Written guide with screenshots: https://docs.stream.studio/en/ndi-screenshare/tutorial-obs/
Install DistroAV: https://github.com/DistroAV/DistroAV/wiki/1.-Installation
ScreenShare on the App Store and Google Play: [links to add]

NDI® is a registered trademark of Vizrt NDI AB. OBS Studio is independent free software.""",
  script="""Want to show an app, a mobile game or a presentation in your OBS stream? You don't need a cable or a capture card: your phone sends its screen over Wi-Fi. Here's how.

You need ScreenShare on iPhone or iPad, or NDI ScreenShare on Android, and OBS Studio on the computer. Both on the same Wi-Fi, ideally 5 gigahertz.

Step one, only once: OBS needs the free DistroAV plugin and the NDI Runtime. Installer on Windows, package on Mac, the link is in the description. Restart OBS, and in the Sources plus menu, "NDI Source" shows up.

Step two, on the phone. First, turn on Do Not Disturb: everything on the screen is sent, notifications included. On iPhone, I pick the Screen tile and tap Start. In the iOS sheet, I select ScreenShare, turn on the microphone if I want to send my voice, and tap "Start Broadcast". On Android, I pick Screen, portrait or landscape, then "Start Streaming". The first time, I allow the sound of my apps and the screen capture.

Step three, in OBS. Plus, NDI Source, a name, OK. In "Source name", I pick my phone: in brackets, "Screenshare" on iPhone, "Android Screen" on Android. And there's my screen.

A portrait screen is narrow: I place it on the side of the scene, at its real size so it stays sharp. On Android, I can also share in landscape.

The sound of my apps comes with the picture, straight into the audio mixer. And the app shows "1" NDI receiver.

The best part: it's always the same NDI source. I switch from the screen to the camera, to photos or a PDF, and OBS follows, with nothing to change.

If the source doesn't show up: sharing started, same Wi-Fi, no guest network or VPN, local network allowed on iPhone, and OBS allowed through the firewall.

The written guide is in the description. Subscribe for the vMix version, and tell me what you're going to share."""),
}

YT["ss-vmix"] = {
 "fr": dict(
  title="Écran de téléphone dans vMix sans câble (NDI) – iPhone, iPad, Android",
  chapters=["00:00 Le résultat", "00:12 Prérequis", "00:25 Lancer le partage", "01:00 Add Input → NDI / Desktop Capture",
            "01:30 Un input pour écran, caméra, photos, PDF", "01:55 Réglages et son", "02:15 Dépannage", "02:35 Conclusion"],
  description="""Ajoutez l'écran de votre iPhone, iPad ou téléphone Android comme input NDI dans vMix, sans rien installer sur le PC. Dans ce tuto : lancer le partage avec ScreenShare ou NDI ScreenShare, Add Input → NDI / Desktop Capture, un seul input pour l'écran, la caméra, les photos et les PDF, réglages et dépannage.

Guide écrit avec captures : https://docs.stream.studio/fr/ndi-screenshare/tutorial-vmix/
ScreenShare sur l'App Store et Google Play : [liens à ajouter]

NDI® est une marque déposée de Vizrt NDI AB. vMix est une marque de StudioCoast Pty Ltd.""",
  script="""Montrer l'écran de votre téléphone dans vMix, en Wi-Fi, sans câble et sans rien installer sur le PC : c'est possible, et ça prend deux minutes.

Il vous faut ScreenShare sur iPhone ou iPad, ou NDI ScreenShare sur Android, et vMix sur votre PC. Le NDI est déjà intégré à vMix. Le téléphone et le PC doivent être sur le même réseau, idéalement du Wi-Fi 5 gigahertz, ou le PC branché en câble sur la box.

Sur le téléphone, j'active d'abord « Ne pas déranger », pour que les notifications ne s'affichent pas en direct. Sur iPhone : tuile Écran, Démarrer, je choisis ScreenShare dans la feuille d'iOS, puis « Démarrer la diffusion ». Sur Android : Écran, je choisis paysage pour avoir une image pleine largeur, puis « Démarrer la diffusion ».

Dans vMix : Add Input, en bas à gauche. Onglet « NDI / Desktop Capture ». Mon téléphone apparaît avec une vignette : entre parenthèses, « Screenshare » sur iPhone, « Android Screen » sur Android. Je le sélectionne, OK. L'input arrive, avec l'image et le son de mes apps.

Et voici l'astuce : c'est un seul input pour tout. Dans l'app, je passe de l'écran à la caméra, à mes photos, ou à un PDF pour présenter des slides. vMix garde le même input. Je prépare ma production une fois, et je change de contenu depuis le téléphone.

Côté réglages : si le Wi-Fi est instable, l'option « Increase Buffer Size » de l'input lisse l'image, avec environ cinq images de délai en plus. Et pour le son, vérifiez que l'audio de l'input est activé dans le mixeur de vMix.

Si le téléphone n'apparaît pas : le partage est-il lancé ? Même Wi-Fi, sans réseau invité ni VPN ? Sur iPhone, autorisez le réseau local pour ScreenShare. Et dans Windows, autorisez vMix sur les réseaux privés.

Le guide complet est en description. Abonnez-vous, et dites-moi en commentaire si vous l'utilisez pour des jeux, des démos ou des présentations."""),
 "en": dict(
  title="Phone screen in vMix without cables (NDI) – iPhone, iPad, Android",
  chapters=["00:00 The result", "00:12 What you need", "00:25 Start sharing", "01:00 Add Input → NDI / Desktop Capture",
            "01:30 One input for screen, camera, photos, PDF", "01:55 Settings and sound", "02:15 Troubleshooting", "02:35 Wrap-up"],
  description="""Add your iPhone, iPad or Android screen as an NDI input in vMix, with nothing to install on the PC. In this tutorial: start sharing with ScreenShare or NDI ScreenShare, Add Input → NDI / Desktop Capture, one input for screen, camera, photos and PDF, settings and troubleshooting.

Written guide with screenshots: https://docs.stream.studio/en/ndi-screenshare/tutorial-vmix/
ScreenShare on the App Store and Google Play: [links to add]

NDI® is a registered trademark of Vizrt NDI AB. vMix is a trademark of StudioCoast Pty Ltd.""",
  script="""Showing your phone screen in vMix, over Wi-Fi, with no cable and nothing to install on the PC: it's possible, and it takes two minutes.

You need ScreenShare on iPhone or iPad, or NDI ScreenShare on Android, and vMix on your PC. NDI is already built into vMix. The phone and the PC must be on the same network, ideally 5 gigahertz Wi-Fi, or the PC wired to the router.

On the phone, I first turn on Do Not Disturb, so notifications don't pop up live. On iPhone: Screen tile, Start, I choose ScreenShare in the iOS sheet, then "Start Broadcast". On Android: Screen, I pick landscape for a full-width picture, then "Start Streaming".

In vMix: Add Input, bottom left. The "NDI / Desktop Capture" tab. My phone shows up with a thumbnail: in brackets, "Screenshare" on iPhone, "Android Screen" on Android. I select it, OK. The input arrives, with the picture and the sound of my apps.

And here's the trick: it's one input for everything. In the app, I switch from the screen to the camera, to my photos, or to a PDF to present slides. vMix keeps the same input. I set up my production once, and change the content from the phone. Perfect for app demos, mobile games and slide decks.

Settings: if the Wi-Fi is unstable, the input's "Increase Buffer Size" option smooths the picture, with about five frames of extra delay. And for sound, check that the input's audio is on in the vMix mixer.

If the phone doesn't show up: is sharing started? Same Wi-Fi, no guest network, no VPN? On iPhone, allow local network access for ScreenShare. And in Windows, allow vMix on private networks.

The full guide is in the description. Subscribe, and tell me in the comments whether you use it for games, demos or presentations."""),
}
