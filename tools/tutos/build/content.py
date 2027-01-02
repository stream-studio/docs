# -*- coding: utf-8 -*-
"""Tutorial texts (EN + FR), one dict per app x software. Steps reference media ids from media.py
with a line '[[media-id]]' where the figure or loop goes."""

DISTROAV_INSTALL = "https://github.com/DistroAV/DistroAV/wiki/1.-Installation"
DISTROAV_TROUBLE = "https://github.com/DistroAV/DistroAV/wiki/2.-Troubleshooting"
DISTROAV_RELEASES = "https://github.com/DistroAV/DistroAV/releases"
NDI_RUNTIME_WIN = "https://ndi.link/NDIRedistV6"
NDI_RUNTIME_MAC = "https://ndi.link/NDIRedistV6Apple"
NDI_TOOLS = "https://ndi.video/tools/"
VMIX_NDI = "https://www.vmix.com/help28/NDINetworkDeviceInterface.html"

# ------------------------------------------------------------------ shared blocks
NET_EN = """- The phone and the computer are on the **same network**: same Wi-Fi, ideally **5 GHz** (or Wi-Fi 6), or the computer wired to the same router. Not a guest network, not mobile data.
- NDI® is heavy: about **45 Mbit/s in 720p**, **100 Mbit/s in 1080p** and **400 Mbit/s in 4K**, per receiver. Start in **720p**."""
NET_FR = """- Le téléphone et l'ordinateur sont sur le **même réseau** : même Wi-Fi, idéalement en **5 GHz** (ou Wi-Fi 6), ou l'ordinateur branché en câble sur la même box. Pas de réseau invité, pas de données mobiles.
- NDI® est gourmand : environ **45 Mbit/s en 720p**, **100 Mbit/s en 1080p** et **400 Mbit/s en 4K**, par récepteur. Commencez en **720p**."""

INSTALL_OBS_EN = f"""OBS Studio doesn't receive NDI® on its own. Install, once:

- **OBS Studio 31.1.1 or later**.
- The free **DistroAV** plugin (formerly *obs-ndi*) and the **NDI Runtime 6** it needs. Follow the [DistroAV installation guide]({DISTROAV_INSTALL}):
  - **Windows**: run the installer from the [DistroAV releases]({DISTROAV_RELEASES}), or in a terminal: `winget install --exact --id DistroAV.DistroAV`. If the NDI Runtime is missing, get it from [ndi.link/NDIRedistV6]({NDI_RUNTIME_WIN}).
  - **Mac**: install the `.pkg` from the [DistroAV releases]({DISTROAV_RELEASES}) (or with Homebrew, see the guide) and the NDI Runtime from [ndi.link/NDIRedistV6Apple]({NDI_RUNTIME_MAC}).
- **Restart OBS.** Under **Sources**, click **+**: the list now includes **NDI Source**."""
INSTALL_OBS_FR = f"""OBS Studio ne reçoit pas NDI® tout seul. À installer une fois :

- **OBS Studio 31.1.1 ou plus récent**.
- Le plugin gratuit **DistroAV** (ex-*obs-ndi*) et le **NDI Runtime 6** dont il a besoin. Suivez le [guide d'installation de DistroAV]({DISTROAV_INSTALL}) (en anglais) :
  - **Windows** : lancez l'installateur depuis les [versions de DistroAV]({DISTROAV_RELEASES}), ou dans un terminal : `winget install --exact --id DistroAV.DistroAV`. S'il manque le NDI Runtime, téléchargez-le sur [ndi.link/NDIRedistV6]({NDI_RUNTIME_WIN}).
  - **Mac** : installez le `.pkg` depuis les [versions de DistroAV]({DISTROAV_RELEASES}) (ou avec Homebrew, voir le guide) et le NDI Runtime depuis [ndi.link/NDIRedistV6Apple]({NDI_RUNTIME_MAC}).
- **Redémarrez OBS.** Sous **Sources**, cliquez sur **+** : la liste contient maintenant **NDI Source**."""

OBS_SETTINGS_EN = """| Where | Setting | Recommended |
|---|---|---|
| OBS → **Settings → Video** | **Base (Canvas) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Output (Scaled) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Common FPS Values** | Same as the phone: 30, or 25 under 50 Hz lighting |
| NDI Source → **Properties** | **Source name** | Your phone |
| NDI Source → **Properties** | **Bandwidth** | Keep the highest quality (default) |
| NDI Source → **Properties** | **Latency mode** | **Normal (safe)**; try a lower mode only if the picture stays smooth |"""
OBS_SETTINGS_FR = """| Où | Réglage (OBS en anglais) | Conseillé |
|---|---|---|
| OBS → **Settings → Video** | **Base (Canvas) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Output (Scaled) Resolution** | 1920x1080 |
| OBS → **Settings → Video** | **Common FPS Values** | Comme le téléphone : 30, ou 25 sous un éclairage 50 Hz |
| NDI Source → **Properties** | **Source name** | Votre téléphone |
| NDI Source → **Properties** | **Bandwidth** | La meilleure qualité (par défaut) |
| NDI Source → **Properties** | **Latency mode** | **Normal (safe)** ; n'essayez un mode plus bas que si l'image reste fluide |"""

FIREWALL_EN = """   - **Windows**: when Windows asks, allow OBS (or vMix) on **private networks**, and set your Wi-Fi or Ethernet connection as **Private**, not Public. Antivirus firewalls can also block NDI.
   - **Mac**: **System Settings → Network → Firewall**: allow incoming connections for OBS. **System Settings → Privacy & Security → Local Network**: allow OBS."""
FIREWALL_FR = """   - **Windows** : quand Windows le demande, autorisez OBS (ou vMix) sur les **réseaux privés**, et réglez votre connexion Wi-Fi ou Ethernet en **Privé**, pas en Public. Les pare-feu d'antivirus peuvent aussi bloquer NDI.
   - **Mac** : **Réglages Système → Réseau → Coupe-feu** : autorisez les connexions entrantes pour OBS. **Réglages Système → Confidentialité et sécurité → Réseau local** : autorisez OBS."""

TUTOS = []

# ================================================================== NDI Camera x OBS
TUTOS.append(dict(
    id="nc-obs", app="ndi-camera", software="OBS Studio", slug="tutorial-obs",
    sidebar={"en": "Tutorial: OBS + NDI", "fr": "Tuto : OBS + NDI"},
    title={"en": "Tutorial: NDI Camera in OBS Studio with NDI®", "fr": "Tuto : NDI Camera dans OBS Studio avec NDI®"},
    description={"en": "Step by step: install DistroAV, start the live on your iPhone or Android phone, add the NDI Source in OBS, then tune sound, delay and quality.",
                 "fr": "Pas à pas : installer DistroAV, lancer le live sur votre iPhone ou téléphone Android, ajouter la NDI Source dans OBS, puis régler le son, le délai et la qualité."},
    time="PT10M",
    tools=["OBS Studio", "DistroAV", "NDI Runtime", "Stream Studio NDI Camera"],
    intro={"en": "This tutorial connects **Stream Studio NDI Camera** (iPhone or Android) to **OBS Studio** over NDI®: the lowest delay and the tally light. It takes about 10 minutes the first time, then a few seconds. No NDI? The [Browser source](/en/ndi-camera/obs/) works with nothing to install.",
           "fr": "Ce tuto connecte **Stream Studio NDI Camera** (iPhone ou Android) à **OBS Studio** en NDI® : le délai le plus faible et le tally. Comptez 10 minutes la première fois, puis quelques secondes. Pas envie d'installer NDI ? La [source Navigateur](/fr/ndi-camera/obs/) fonctionne sans rien installer."},
    before={"en": NET_EN, "fr": NET_FR},
    steps=[
        dict(title={"en": "Install DistroAV and the NDI Runtime", "fr": "Installer DistroAV et le NDI Runtime"},
             body={"en": INSTALL_OBS_EN + "\n\n[[obs-01-ndi-source-in-menu]]", "fr": INSTALL_OBS_FR + "\n\n[[obs-01-ndi-source-in-menu]]"}),
        dict(title={"en": "Name the phone and choose the quality", "fr": "Nommer le téléphone et choisir la qualité"},
             body={"en": """Open **Stream Studio NDI Camera**.

- **Name**: on iPhone, **General settings → Device Name**; on Android, **Settings → Device name**. This is the name OBS will show. Give each phone its own name, for example « iPhone – Cam 1 ».
- **Resolution**: **720p · recommended** to start. Choose **1080p** on fast 5 GHz Wi-Fi, **4K** with a USB-C Ethernet adapter.
- **Frame rate** (**Video → Frame rate**): **25 or 50 fps** under 50 Hz lighting (Europe…), **30 or 60 fps** under 60 Hz lighting (North America…). This avoids flicker.

On iPhone, allow **Local network** when the app asks: without it, the computer can't see the iPhone.

[[nc-02-settings-iphone]]
[[nc-02-settings-android]]""",
                   "fr": """Ouvrez **Stream Studio NDI Camera**.

- **Nom** : sur iPhone, **Réglages → Nom de l'appareil** ; sur Android, **Réglages → Nom de l'appareil**. C'est le nom qu'OBS affichera. Donnez un nom différent à chaque téléphone, par exemple « iPhone – Cam 1 ».
- **Résolution** : **720p · recommandé** pour commencer. **1080p** sur un Wi-Fi 5 GHz rapide, **4K** avec un adaptateur Ethernet USB-C.
- **Images par seconde** (**Vidéo → Images par seconde**) : **25 ou 50** sous un éclairage 50 Hz (Europe…), **30 ou 60** sous un éclairage 60 Hz (Amérique du Nord…). Cela évite le scintillement.

Sur iPhone, autorisez le **Réseau local** quand l'app le demande : sans lui, l'ordinateur ne voit pas l'iPhone.

[[nc-02-settings-iphone]]
[[nc-02-settings-android]]"""}),
        dict(title={"en": "Start the live", "fr": "Lancer le live"},
             body={"en": """Tap **Live** (iPhone) or **Start live** (Android). The badge shows **LIVE** and your camera name. Your computer can only see the phone **while it is live**.

[[nc-03-live-iphone]]""",
                   "fr": """Touchez **Live** (iPhone) ou **Lancer le live** (Android). Le badge affiche **LIVE** (**EN DIRECT** sur Android) et le nom de votre caméra. L'ordinateur ne voit le téléphone **que pendant le live**.

[[nc-03-live-iphone]]"""}),
        dict(title={"en": "Add an NDI Source in OBS", "fr": "Ajouter une NDI Source dans OBS"},
             body={"en": """In OBS, under **Sources**, click **+** and choose **NDI Source**. Keep **Create new**, type a name (for example « iPhone – Cam 1 ») and click **OK**.

[[nc-obs-04-create-source]]""",
                   "fr": """Dans OBS, sous **Sources**, cliquez sur **+** et choisissez **NDI Source**. Gardez **Create new**, tapez un nom (par exemple « iPhone – Cam 1 ») et cliquez sur **OK**.

[[nc-obs-04-create-source]]"""}),
        dict(title={"en": "Select your phone in Source name", "fr": "Choisir votre téléphone dans Source name"},
             body={"en": """The properties window opens. Open the **Source name** list and pick your phone. NDI lists sources as « NETWORK-NAME (camera name) », for example « IPHONE (iPhone – Cam 1) »: look for your camera name in brackets. The picture appears in the preview. Click **OK**.

[[nc-obs-loop-select-source]]
[[nc-obs-05-source-name]]

The phone isn't in the list? See [Troubleshooting](#troubleshooting) below.""",
                   "fr": """La fenêtre des propriétés s'ouvre. Dépliez la liste **Source name** et choisissez votre téléphone. NDI affiche les sources sous la forme « NOM-RÉSEAU (nom de la caméra) », par exemple « IPHONE (iPhone – Cam 1) » : cherchez le nom de votre caméra entre parenthèses. L'image apparaît dans l'aperçu. Cliquez sur **OK**.

[[nc-obs-loop-select-source]]
[[nc-obs-05-source-name]]

Le téléphone n'est pas dans la liste ? Voir [Dépannage](#dépannage) plus bas."""}),
        dict(title={"en": "Fit the picture and check the connection", "fr": "Ajuster l'image et vérifier la connexion"},
             body={"en": """Right-click the source → **Transform → Fit to screen** (Ctrl+F on Windows, Cmd+F on Mac). On the phone, the badge now shows **1 connected**.

[[nc-obs-06-in-scene]]

Leave the source in your scene: OBS shows nothing while the phone isn't live, and the picture comes back by itself when you start the live again.""",
                   "fr": """Clic droit sur la source → **Transform → Fit to screen** (Ctrl+F sur Windows, Cmd+F sur Mac). Sur le téléphone, le badge affiche maintenant **1 connecté(s)**.

[[nc-obs-06-in-scene]]

Laissez la source dans votre scène : OBS n'affiche rien tant que le téléphone n'est pas en live, et l'image revient toute seule quand vous relancez le live."""}),
        dict(title={"en": "Sound", "fr": "Le son"},
             body={"en": """With NDI, the phone's sound comes **with the picture**: it appears in OBS's **Audio Mixer** under the source name. Choose the microphone in the app's **Audio** panel (built-in mic, wired mic, AirPods…). The microphone button must not be red (muted).

[[nc-obs-07-audio-mixer]]

Sound ahead of or behind the picture? In the Audio Mixer, open the source's menu → **Advanced Audio Properties** and adjust **Sync Offset**.""",
                   "fr": """En NDI, le son du téléphone arrive **avec l'image** : il apparaît dans le **mixeur audio** d'OBS sous le nom de la source. Choisissez le micro dans le panneau **Audio** de l'app (micro intégré, micro filaire, AirPods…). Le bouton micro ne doit pas être rouge (coupé).

[[nc-obs-07-audio-mixer]]

Son en avance ou en retard sur l'image ? Dans le mixeur audio, ouvrez le menu de la source → **Advanced Audio Properties** et ajustez **Sync Offset**."""}),
    ],
    settings={"en": OBS_SETTINGS_EN + "\n\n[[obs-08-video-settings]]", "fr": OBS_SETTINGS_FR + "\n\n[[obs-08-video-settings]]"},
    latency={"en": """- NDI gives the **lowest delay** of the app's three outputs, provided the network keeps up.
- Watch the app's **network pill**: green = OK, orange = limited, red = saturated. When it's red, tap the **Switch to 720p** banner.
- Stabilization adds a little delay: turn it off for the shortest delay.
- Several receivers (OBS on two computers…) each get their own NDI copy: the bandwidth adds up.""",
             "fr": """- NDI donne le **délai le plus faible** des trois sorties de l'app, à condition que le réseau suive.
- Regardez la **pastille réseau** de l'app : vert = OK, orange = limite, rouge = saturé. En rouge, touchez le bandeau **Passer en 720p**.
- La stabilisation ajoute un peu de délai : désactivez-la pour le délai le plus court.
- Plusieurs récepteurs (OBS sur deux ordinateurs…) reçoivent chacun leur copie NDI : le débit s'additionne."""},
    trouble={"en": f"""**The phone isn't in the Source name list**

1. Is the live on? The phone only exists on the network during the live.
2. iPhone: **Settings → Privacy & Security → Local Network** → turn on NDI Camera.
3. Same network and same subnet? Guest, hotel, office or school Wi-Fi often use **client isolation** (AP isolation): devices can't see each other. Use your own router or the phone's hotspot.
4. Firewall:
{FIREWALL_EN}
5. VPN: turn it off on the computer and on the phone.
6. **Quick test**: open `http://PHONE-IP:8080` in a browser on the computer (the link is in **Browser pages** in the app's settings). If the page loads, the network is fine: NDI discovery (**mDNS**) is blocked, or DistroAV/the NDI Runtime is missing. Allow multicast/mDNS in the router, or add the phone's IP address in **NDI Access Manager → Remote Sources** (free [NDI Tools]({NDI_TOOLS})), then restart OBS.
7. Still nothing: restart the app and OBS. More in the [DistroAV troubleshooting guide]({DISTROAV_TROUBLE}).

**The picture stutters or freezes**

- Lower the resolution to **720p**, move closer to the router, use **5 GHz** Wi-Fi, wire the computer, or use a **USB-C Ethernet adapter** on the phone.
- Match the frame rates (phone and OBS: both 30 or both 25).
- A hot phone slows down: plug it in, remove the case.

**No sound**

- The microphone button in the app isn't red; the app has microphone access.
- The source isn't muted in OBS's **Audio Mixer**.
- AirPods are connected to the phone, not to the computer.

Full list: [Troubleshooting](/en/ndi-camera/troubleshooting/).""",
             "fr": f"""**Le téléphone n'apparaît pas dans Source name**

1. Le live est-il lancé ? Le téléphone n'existe sur le réseau que pendant le live.
2. iPhone : **Réglages → Confidentialité et sécurité → Réseau local** → activez NDI Camera.
3. Même réseau et même sous-réseau ? Les Wi-Fi invités, d'hôtel, de bureau ou d'école utilisent souvent l'**isolation des clients** (isolation AP) : les appareils ne se voient pas. Utilisez votre propre box ou le partage de connexion du téléphone.
4. Pare-feu :
{FIREWALL_FR}
5. VPN : coupez-le sur l'ordinateur et sur le téléphone.
6. **Test rapide** : ouvrez `http://IP-DU-TÉLÉPHONE:8080` dans un navigateur de l'ordinateur (le lien est dans **Pages navigateur**, dans les réglages de l'app). Si la page s'affiche, le réseau va bien : la découverte NDI (**mDNS**) est bloquée, ou DistroAV/le NDI Runtime manque. Autorisez le multicast/mDNS dans la box, ou ajoutez l'adresse IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools]({NDI_TOOLS}) gratuits), puis redémarrez OBS.
7. Toujours rien : redémarrez l'app et OBS. Plus de pistes dans le [guide de dépannage de DistroAV]({DISTROAV_TROUBLE}) (en anglais).

**L'image saccade ou se fige**

- Passez en **720p**, rapprochez-vous de la box, utilisez le Wi-Fi **5 GHz**, branchez l'ordinateur en câble, ou un **adaptateur Ethernet USB-C** sur le téléphone.
- Alignez les cadences (téléphone et OBS : tous deux à 30 ou tous deux à 25).
- Un téléphone chaud ralentit : branchez-le, retirez la coque.

**Pas de son**

- Le bouton micro de l'app n'est pas rouge ; l'app a accès au micro.
- La source n'est pas coupée dans le **mixeur audio** d'OBS.
- Les AirPods sont connectés au téléphone, pas à l'ordinateur.

Liste complète : [Dépannage](/fr/ndi-camera/troubleshooting/)."""},
))

# ================================================================== NDI Camera x vMix
TUTOS.append(dict(
    id="nc-vmix", app="ndi-camera", software="vMix", slug="tutorial-vmix",
    sidebar={"en": "Tutorial: vMix + NDI", "fr": "Tuto : vMix + NDI"},
    title={"en": "Tutorial: NDI Camera in vMix", "fr": "Tuto : NDI Camera dans vMix"},
    description={"en": "Step by step: add your iPhone or Android phone as an NDI® input in vMix, use the tally light, and fix a missing source or a stuttering picture.",
                 "fr": "Pas à pas : ajouter votre iPhone ou téléphone Android comme input NDI® dans vMix, utiliser le tally, et régler une source absente ou une image saccadée."},
    time="PT5M",
    tools=["vMix", "Stream Studio NDI Camera"],
    intro={"en": "vMix receives NDI® out of the box: there is **nothing to install** on the computer. This tutorial adds **Stream Studio NDI Camera** (iPhone or Android) as a vMix input, with the tally light on the phone.",
           "fr": "vMix reçoit NDI® nativement : **rien à installer** sur l'ordinateur. Ce tuto ajoute **Stream Studio NDI Camera** (iPhone ou Android) comme input vMix, avec le tally sur le téléphone."},
    before={"en": NET_EN + "\n- vMix runs on **Windows**. When Windows asks, allow vMix on **private networks**.",
            "fr": NET_FR + "\n- vMix fonctionne sous **Windows**. Quand Windows le demande, autorisez vMix sur les **réseaux privés**."},
    steps=[
        dict(title={"en": "Name the phone and choose the quality", "fr": "Nommer le téléphone et choisir la qualité"},
             body={"en": """Open **Stream Studio NDI Camera**. Set the **Device Name** (iPhone: **General settings**; Android: **Settings → Device name**), for example « Cam 1 – Host »: it's the name vMix shows. Start in **720p · recommended**, with **25 fps** (50 Hz countries) or **30 fps** (60 Hz countries), like your vMix project.

[[nc-02-settings-iphone]]""",
                   "fr": """Ouvrez **Stream Studio NDI Camera**. Réglez le **Nom de l'appareil** (iPhone et Android : **Réglages**), par exemple « Cam 1 – Animateur » : c'est le nom que vMix affiche. Commencez en **720p · recommandé**, à **25 i/s** (pays en 50 Hz) ou **30 i/s** (pays en 60 Hz), comme votre projet vMix.

[[nc-02-settings-iphone]]"""}),
        dict(title={"en": "Start the live", "fr": "Lancer le live"},
             body={"en": """Tap **Live** (iPhone) or **Start live** (Android). The badge shows **LIVE** and your camera name.

[[nc-03-live-iphone]]""",
                   "fr": """Touchez **Live** (iPhone) ou **Lancer le live** (Android). Le badge affiche **LIVE** et le nom de votre caméra.

[[nc-03-live-iphone]]"""}),
        dict(title={"en": "Add the NDI input in vMix", "fr": "Ajouter l'input NDI dans vMix"},
             body={"en": f"""1. Click **Add Input** at the bottom left.
2. Open the **NDI / Desktop Capture** tab. NDI sources on the network appear automatically with a thumbnail, grouped by device name.
3. Select your phone, for example « IPHONE (Cam 1 – Host) », and click **OK**. The input appears with the picture and the sound.

[[nc-vmix-04-add-input]]
[[nc-vmix-loop-add-input]]
[[nc-vmix-05-ndi-tab]]

To change the source of an input later, right-click it. Reference: [vMix NDI help]({VMIX_NDI}).""",
                   "fr": f"""1. Cliquez sur **Add Input** en bas à gauche.
2. Ouvrez l'onglet **NDI / Desktop Capture**. Les sources NDI du réseau apparaissent automatiquement avec une vignette, classées par nom d'appareil.
3. Choisissez votre téléphone, par exemple « IPHONE (Cam 1 – Animateur) », et cliquez sur **OK**. L'input apparaît avec l'image et le son.

[[nc-vmix-04-add-input]]
[[nc-vmix-loop-add-input]]
[[nc-vmix-05-ndi-tab]]

Pour changer la source d'un input plus tard, faites un clic droit dessus. Référence : [aide NDI de vMix]({VMIX_NDI}) (en anglais)."""}),
        dict(title={"en": "Use the tally light", "fr": "Utiliser le tally"},
             body={"en": """vMix tells the phone when it's on air:

- input in **Preview** → **green border** on the phone;
- input on **Program** → **red border** and **On air** in the badge.

The person on camera knows when they're live, handy in [multi-camera](/en/ndi-camera/multicam/).

[[nc-vmix-06-tally-program]]
[[nc-06-tally-iphone]]""",
                   "fr": """vMix indique au téléphone quand il est à l'antenne :

- input en **Preview** → **bordure verte** sur le téléphone ;
- input au **Program** → **bordure rouge** et **À l'antenne** dans le badge.

La personne filmée sait quand elle est en direct, pratique en [multicam](/fr/ndi-camera/multicam/).

[[nc-vmix-06-tally-program]]
[[nc-06-tally-iphone]]"""}),
        dict(title={"en": "Sound and input settings", "fr": "Son et réglages de l'input"},
             body={"en": """- The NDI input carries the phone's sound: check that the input's audio is on in the vMix audio mixer. Choose the microphone in the app's **Audio** panel. If the level is too hot, vMix's input **Audio Settings** offer a **-20dB Pad**.
- vMix's NDI input has **Low Bandwidth Mode** (lighter, lower quality) and **Increase Buffer Size** (smoother on unstable Wi-Fi, about 5 frames more delay). Leave both off unless you need them.

[[nc-vmix-07-input-settings]]""",
                   "fr": """- L'input NDI transporte le son du téléphone : vérifiez que l'audio de l'input est activé dans le mixeur audio de vMix. Choisissez le micro dans le panneau **Audio** de l'app. Si le niveau est trop fort, les **Audio Settings** de l'input proposent un **-20dB Pad**.
- L'input NDI de vMix propose **Low Bandwidth Mode** (plus léger, qualité moindre) et **Increase Buffer Size** (plus fluide sur un Wi-Fi instable, environ 5 images de délai en plus). Laissez-les décochées sauf besoin.

[[nc-vmix-07-input-settings]]"""}),
    ],
    settings={"en": """| Where | Setting | Recommended |
|---|---|---|
| App | **Resolution** | **720p · recommended**; 1080p on fast 5 GHz Wi-Fi or cable |
| App | **Frame rate** | Same as the vMix project (25 or 30, 50 or 60) |
| App | **Device Name** | One clear name per phone |
| vMix NDI input | **Low Bandwidth Mode** | Off (on only for a preview or a weak network) |
| vMix NDI input | **Increase Buffer Size** | Off; on if the Wi-Fi is unstable |""",
              "fr": """| Où | Réglage | Conseillé |
|---|---|---|
| App | **Résolution** | **720p · recommandé** ; 1080p en Wi-Fi 5 GHz rapide ou en câble |
| App | **Images par seconde** | Comme le projet vMix (25 ou 30, 50 ou 60) |
| App | **Nom de l'appareil** | Un nom clair par téléphone |
| Input NDI vMix | **Low Bandwidth Mode** | Décoché (coché seulement pour un aperçu ou un réseau faible) |
| Input NDI vMix | **Increase Buffer Size** | Décoché ; coché si le Wi-Fi est instable |"""},
    latency={"en": """- NDI is the lowest-delay output of the app. **Increase Buffer Size** trades about 5 frames of delay for smoothness.
- The app's network pill turns orange or red when the network can't keep up: switch to 720p or use a cable.
- Each NDI receiver (vMix plus a monitor, for example) gets its own copy: the bandwidth adds up.""",
             "fr": """- NDI est la sortie la plus rapide de l'app. **Increase Buffer Size** échange environ 5 images de délai contre de la fluidité.
- La pastille réseau de l'app passe à l'orange ou au rouge quand le réseau ne suit pas : passez en 720p ou en câble.
- Chaque récepteur NDI (vMix plus un moniteur, par exemple) reçoit sa propre copie : le débit s'additionne."""},
    trouble={"en": f"""**The phone isn't in the NDI / Desktop Capture list**

1. The live is on (**LIVE** badge).
2. iPhone: **Local Network** allowed for NDI Camera in iOS **Settings → Privacy & Security**.
3. Same network, no guest Wi-Fi or client isolation, no VPN.
4. Windows firewall: vMix allowed on **private networks**, and the network set as **Private**. Antivirus firewalls can block NDI too.
5. Quick test: open `http://PHONE-IP:8080` in a browser on the PC. If it loads, NDI discovery (mDNS) is blocked: allow multicast in the router, or add the phone's IP in **NDI Access Manager → Remote Sources** (free [NDI Tools]({NDI_TOOLS})), then restart vMix.
6. No NDI at all? vMix can show the phone through a **Web Browser** input with `http://PHONE-IP:8080` (no tally, much less bandwidth).

**The picture stutters**: switch to 720p, use 5 GHz Wi-Fi or a cable, try **Increase Buffer Size**, match the frame rate to the project.

**No sound**: the input's audio is on in vMix, the app's microphone isn't muted.

Full list: [Troubleshooting](/en/ndi-camera/troubleshooting/).""",
             "fr": f"""**Le téléphone n'est pas dans la liste NDI / Desktop Capture**

1. Le live est lancé (badge **LIVE**).
2. iPhone : **Réseau local** autorisé pour NDI Camera dans **Réglages → Confidentialité et sécurité**.
3. Même réseau, pas de Wi-Fi invité ni d'isolation des clients, pas de VPN.
4. Pare-feu Windows : vMix autorisé sur les **réseaux privés**, et le réseau réglé en **Privé**. Les pare-feu d'antivirus peuvent aussi bloquer NDI.
5. Test rapide : ouvrez `http://IP-DU-TÉLÉPHONE:8080` dans un navigateur du PC. Si la page s'affiche, la découverte NDI (mDNS) est bloquée : autorisez le multicast dans la box, ou ajoutez l'IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools]({NDI_TOOLS}) gratuits), puis redémarrez vMix.
6. Pas de NDI du tout ? vMix peut afficher le téléphone avec un input **Web Browser** et `http://IP-DU-TÉLÉPHONE:8080` (sans tally, beaucoup moins de débit).

**L'image saccade** : passez en 720p, Wi-Fi 5 GHz ou câble, essayez **Increase Buffer Size**, alignez la cadence sur le projet.

**Pas de son** : l'audio de l'input est activé dans vMix, le micro de l'app n'est pas coupé.

Liste complète : [Dépannage](/fr/ndi-camera/troubleshooting/)."""},
))

# ================================================================== ScreenShare x OBS
SS_START_EN = """- **iPhone and iPad** (**ScreenShare**): choose the **Screen** tile and tap **Start**. In the iOS sheet, choose **ScreenShare**, turn the **microphone** on if you want to send your voice, then tap **Start Broadcast**. For **Camera**, **Photos** or **PDF**, tap **Start Camera**, **Start Photos** or **Start PDF**.
- **Android** (**NDI ScreenShare**): choose **Screen** in the bottom bar, **Portrait** or **Landscape**, then tap **Start Streaming**. The first time, **Sound of your apps**: tap **Allow** (or **Continue without sound**), then accept Android's screen capture prompt."""
SS_START_FR = """- **iPhone et iPad** (**ScreenShare**) : choisissez la tuile **Écran** et touchez **Démarrer**. Dans la feuille iOS, choisissez **ScreenShare**, activez le **micro** si vous voulez envoyer votre voix, puis touchez **Démarrer la diffusion**. Pour **Caméra**, **Photos** ou **PDF**, touchez **Lancer la caméra**, **Lancer les photos** ou **Lancer le PDF**.
- **Android** (**NDI ScreenShare**) : choisissez **Écran** dans la barre du bas, **Portrait** ou **Paysage**, puis touchez **Démarrer la diffusion**. La première fois, **Son de vos apps** : touchez **Autoriser** (ou **Continuer sans le son**), puis acceptez la demande de capture d'écran d'Android."""

TUTOS.append(dict(
    id="ss-obs", app="ndi-screenshare", software="OBS Studio", slug="tutorial-obs",
    sidebar={"en": "Tutorial: OBS + NDI", "fr": "Tuto : OBS + NDI"},
    title={"en": "Tutorial: share your phone screen in OBS Studio with NDI®", "fr": "Tuto : partager l'écran du téléphone dans OBS Studio avec NDI®"},
    description={"en": "Step by step: install DistroAV, start sharing with ScreenShare (iPhone, iPad) or NDI ScreenShare (Android), add the NDI Source in OBS and lay it out.",
                 "fr": "Pas à pas : installer DistroAV, lancer le partage avec ScreenShare (iPhone, iPad) ou NDI ScreenShare (Android), ajouter la NDI Source dans OBS et la placer."},
    time="PT10M",
    tools=["OBS Studio", "DistroAV", "NDI Runtime", "ScreenShare / NDI ScreenShare"],
    intro={"en": "This tutorial sends your phone's **screen** (or its camera, photos or a PDF) to **OBS Studio** as an NDI® source, over Wi-Fi, with no cable and no capture card.",
           "fr": "Ce tuto envoie l'**écran** de votre téléphone (ou sa caméra, des photos ou un PDF) dans **OBS Studio** comme source NDI®, en Wi-Fi, sans câble ni carte d'acquisition."},
    before={"en": "- The phone and the computer are on the **same Wi-Fi network** (ideally 5 GHz), or the computer is wired to the same router. Not a guest network, not mobile data.\n- iPhone and iPad: allow **Local network** when ScreenShare asks.",
            "fr": "- Le téléphone et l'ordinateur sont sur le **même réseau Wi-Fi** (idéalement en 5 GHz), ou l'ordinateur est branché en câble sur la même box. Pas de réseau invité, pas de données mobiles.\n- iPhone et iPad : autorisez le **Réseau local** quand ScreenShare le demande."},
    steps=[
        dict(title={"en": "Install DistroAV and the NDI Runtime", "fr": "Installer DistroAV et le NDI Runtime"},
             body={"en": INSTALL_OBS_EN + "\n\n[[obs-01-ndi-source-in-menu]]", "fr": INSTALL_OBS_FR + "\n\n[[obs-01-ndi-source-in-menu]]"}),
        dict(title={"en": "Start sharing on the phone", "fr": "Lancer le partage sur le téléphone"},
             body={"en": SS_START_EN + "\n\n[[ss-02-iphone-broadcast-sheet]]\n[[ss-02-android-start]]\n[[ss-03-android-sound]]\n\nTurn on **Do Not Disturb** first: notifications on the screen are sent too.",
                   "fr": SS_START_FR + "\n\n[[ss-02-iphone-broadcast-sheet]]\n[[ss-02-android-start]]\n[[ss-03-android-sound]]\n\nActivez d'abord **Ne pas déranger** : les notifications à l'écran sont envoyées aussi."}),
        dict(title={"en": "Add the NDI Source and pick the phone", "fr": "Ajouter la NDI Source et choisir le téléphone"},
             body={"en": """In OBS, under **Sources**, click **+** → **NDI Source**, name it (for example « Phone screen ») and click **OK**. In **Source name**, pick:

- iPhone and iPad: « YOUR-DEVICE (Screenshare) »
- Android: « YOUR-DEVICE (Android Screen) »

The first part is your phone's network name. Click **OK**.

[[ss-obs-loop-select-source]]
[[ss-obs-04-source-name]]""",
                   "fr": """Dans OBS, sous **Sources**, cliquez sur **+** → **NDI Source**, nommez-la (par exemple « Écran téléphone ») et cliquez sur **OK**. Dans **Source name**, choisissez :

- iPhone et iPad : « VOTRE-APPAREIL (Screenshare) »
- Android : « VOTRE-APPAREIL (Android Screen) »

La première partie est le nom réseau de votre téléphone. Cliquez sur **OK**.

[[ss-obs-loop-select-source]]
[[ss-obs-04-source-name]]"""}),
        dict(title={"en": "Place the picture", "fr": "Placer l'image"},
             body={"en": """Right-click the source → **Transform → Fit to screen**. A portrait phone screen is narrow: place it on one side of your scene, or share in **Landscape** on Android. Scale it to its real size rather than stretching it, or it will look blurry.

[[ss-obs-05-layout]]

Leave the source in the scene: it stays the **same NDI source** whatever you share (Screen, Camera, Photos, PDF), and the picture comes back as soon as you start again.""",
                   "fr": """Clic droit sur la source → **Transform → Fit to screen**. Un écran de téléphone en portrait est étroit : placez-le sur un côté de la scène, ou partagez en **Paysage** sur Android. Gardez une taille proche de la taille réelle plutôt que d'étirer l'image, sinon elle sera floue.

[[ss-obs-05-layout]]

Laissez la source dans la scène : c'est la **même source NDI** quoi que vous partagiez (Écran, Caméra, Photos, PDF), et l'image revient dès que vous relancez."""}),
        dict(title={"en": "Check the connection and the sound", "fr": "Vérifier la connexion et le son"},
             body={"en": """The app shows **1** in **NDI receivers**: OBS receives the picture.

[[ss-07-receivers]]

The sound comes with the NDI source: the sound of your apps (and your voice on iPhone if you turned the microphone on; the phone microphone with the Camera source). Check the source isn't muted in OBS's **Audio Mixer**. Photos and PDF send no sound.""",
                   "fr": """L'app affiche **1** dans **Récepteurs NDI** : OBS reçoit l'image.

[[ss-07-receivers]]

Le son arrive avec la source NDI : le son de vos apps (et votre voix sur iPhone si vous avez activé le micro ; le micro du téléphone avec la source Caméra). Vérifiez que la source n'est pas coupée dans le **mixeur audio** d'OBS. Photos et PDF n'envoient pas de son."""}),
    ],
    settings={"en": OBS_SETTINGS_EN + "\n\nPhotos and PDF are sent in 1080p: a 1920x1080 canvas shows them at full quality.\n\n[[obs-08-video-settings]]",
              "fr": OBS_SETTINGS_FR + "\n\nPhotos et PDF sont envoyés en 1080p : un canevas 1920x1080 les affiche en pleine qualité.\n\n[[obs-08-video-settings]]"},
    latency={"en": """- Use **5 GHz** Wi-Fi close to the router, and wire the computer: only the phone then uses Wi-Fi.
- Avoid heavy traffic on the same Wi-Fi (downloads, backups, video calls).
- Keep the phone plugged in and cool.
- Photos and PDF need far less bandwidth than the screen or the camera.
- Android on a weak network: the [Web Viewer](/en/ndi-screenshare/web-viewer/) in an OBS Browser source is lighter than NDI.""",
             "fr": """- Wi-Fi **5 GHz** près de la box, et l'ordinateur en câble : seul le téléphone utilise alors le Wi-Fi.
- Évitez le trafic lourd sur le même Wi-Fi (téléchargements, sauvegardes, visios).
- Gardez le téléphone branché et au frais.
- Photos et PDF demandent bien moins de débit que l'écran ou la caméra.
- Android sur un réseau faible : le [Web Viewer](/fr/ndi-screenshare/web-viewer/) dans une source Navigateur d'OBS est plus léger que NDI."""},
    trouble={"en": f"""**The source isn't in the Source name list**

1. Sharing is started (the app shows **LIVE** on iPhone/iPad, the stream timer on Android).
2. iPhone and iPad: **Settings → Privacy & Security → Local Network** → turn on **ScreenShare**.
3. Same Wi-Fi, same subnet, no guest network or **client isolation**, no VPN.
4. Firewall:
{FIREWALL_EN}
5. DistroAV **and** the NDI Runtime are installed (otherwise there's no **NDI Source** in OBS).
6. Discovery blocked (**mDNS**/multicast): allow multicast or mDNS in the router, or add the phone's IP address in **NDI Access Manager → Remote Sources** (free [NDI Tools]({NDI_TOOLS})), then restart OBS. Android quick test: open the Web Viewer link on the computer; if it plays, the network is fine.

**Black picture**: apps that protect their videos send black (copy protection). On iPhone, check that **ScreenShare** was selected in the iOS sheet.

**No sound**: on iPhone, turn the microphone on in the iOS sheet for your voice; on Android, allow the microphone for NDI ScreenShare (**Settings → Apps → NDI ScreenShare → Permissions**) and restart streaming; in OBS, unmute the source.

Full list: [Troubleshooting](/en/ndi-screenshare/troubleshooting/).""",
             "fr": f"""**La source n'est pas dans Source name**

1. Le partage est lancé (l'app affiche **EN DIRECT** sur iPhone/iPad, le chrono sur Android).
2. iPhone et iPad : **Réglages → Confidentialité et sécurité → Réseau local** → activez **ScreenShare**.
3. Même Wi-Fi, même sous-réseau, pas de réseau invité ni d'**isolation des clients**, pas de VPN.
4. Pare-feu :
{FIREWALL_FR}
5. DistroAV **et** le NDI Runtime sont installés (sinon pas de **NDI Source** dans OBS).
6. Découverte bloquée (**mDNS**/multicast) : autorisez le multicast ou mDNS dans la box, ou ajoutez l'adresse IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools]({NDI_TOOLS}) gratuits), puis redémarrez OBS. Test rapide sur Android : ouvrez le lien Web Viewer sur l'ordinateur ; s'il s'affiche, le réseau va bien.

**Image noire** : les apps qui protègent leurs vidéos envoient du noir (protection anticopie). Sur iPhone, vérifiez que **ScreenShare** était choisi dans la feuille iOS.

**Pas de son** : sur iPhone, activez le micro dans la feuille iOS pour votre voix ; sur Android, autorisez le micro pour NDI ScreenShare (**Paramètres → Applications → NDI ScreenShare → Autorisations**) et relancez la diffusion ; dans OBS, réactivez le son de la source.

Liste complète : [Dépannage](/fr/ndi-screenshare/troubleshooting/)."""},
))

# ================================================================== ScreenShare x vMix
TUTOS.append(dict(
    id="ss-vmix", app="ndi-screenshare", software="vMix", slug="tutorial-vmix",
    sidebar={"en": "Tutorial: vMix + NDI", "fr": "Tuto : vMix + NDI"},
    title={"en": "Tutorial: share your phone screen in vMix", "fr": "Tuto : partager l'écran du téléphone dans vMix"},
    description={"en": "Step by step: add your phone's screen, camera, photos or PDF as an NDI® input in vMix. Nothing to install on the PC.",
                 "fr": "Pas à pas : ajouter l'écran, la caméra, des photos ou un PDF du téléphone comme input NDI® dans vMix. Rien à installer sur le PC."},
    time="PT5M",
    tools=["vMix", "ScreenShare / NDI ScreenShare"],
    intro={"en": "vMix receives NDI® out of the box. This tutorial adds your phone's screen, shared with **ScreenShare** (iPhone, iPad) or **NDI ScreenShare** (Android), as a vMix input.",
           "fr": "vMix reçoit NDI® nativement. Ce tuto ajoute l'écran du téléphone, partagé avec **ScreenShare** (iPhone, iPad) ou **NDI ScreenShare** (Android), comme input vMix."},
    before={"en": "- The phone and the PC are on the **same network** (same Wi-Fi, ideally 5 GHz; the PC can be wired to the same router).\n- When Windows asks, allow vMix on **private networks**.",
            "fr": "- Le téléphone et le PC sont sur le **même réseau** (même Wi-Fi, idéalement 5 GHz ; le PC peut être en câble sur la même box).\n- Quand Windows le demande, autorisez vMix sur les **réseaux privés**."},
    steps=[
        dict(title={"en": "Start sharing on the phone", "fr": "Lancer le partage sur le téléphone"},
             body={"en": SS_START_EN + "\n\n[[ss-02-iphone-broadcast-sheet]]\n[[ss-02-android-start]]",
                   "fr": SS_START_FR + "\n\n[[ss-02-iphone-broadcast-sheet]]\n[[ss-02-android-start]]"}),
        dict(title={"en": "Add the NDI input", "fr": "Ajouter l'input NDI"},
             body={"en": f"""1. In vMix, click **Add Input** at the bottom left.
2. Open the **NDI / Desktop Capture** tab.
3. Select « YOUR-DEVICE (Screenshare) » (iPhone, iPad) or « YOUR-DEVICE (Android Screen) » (Android) and click **OK**.

[[ss-vmix-loop-add-input]]
[[ss-vmix-03-ndi-tab]]

Reference: [vMix NDI help]({VMIX_NDI}).""",
                   "fr": f"""1. Dans vMix, cliquez sur **Add Input** en bas à gauche.
2. Ouvrez l'onglet **NDI / Desktop Capture**.
3. Choisissez « VOTRE-APPAREIL (Screenshare) » (iPhone, iPad) ou « VOTRE-APPAREIL (Android Screen) » (Android) et cliquez sur **OK**.

[[ss-vmix-loop-add-input]]
[[ss-vmix-03-ndi-tab]]

Référence : [aide NDI de vMix]({VMIX_NDI}) (en anglais)."""}),
        dict(title={"en": "One input for all sources", "fr": "Un seul input pour toutes les sources"},
             body={"en": """The input shows the picture and the sound. Switch from **Screen** to **Camera**, **Photos** or **PDF** in the app: vMix keeps the **same input**. The app shows **1** in **NDI receivers**.

[[ss-vmix-04-input]]
[[ss-07-receivers]]""",
                   "fr": """L'input affiche l'image et le son. Passez d'**Écran** à **Caméra**, **Photos** ou **PDF** dans l'app : vMix garde le **même input**. L'app affiche **1** dans **Récepteurs NDI**.

[[ss-vmix-04-input]]
[[ss-07-receivers]]"""}),
    ],
    settings={"en": """| Where | Setting | Recommended |
|---|---|---|
| Phone | **Do Not Disturb** | On before going live |
| Android app | **Portrait / Landscape** | Landscape for a full-width picture |
| vMix NDI input | **Low Bandwidth Mode** | Off, unless the network is weak |
| vMix NDI input | **Increase Buffer Size** | Off; on if the Wi-Fi is unstable (about 5 frames more delay) |""",
              "fr": """| Où | Réglage | Conseillé |
|---|---|---|
| Téléphone | **Ne pas déranger** | Activé avant le direct |
| App Android | **Portrait / Paysage** | Paysage pour une image pleine largeur |
| Input NDI vMix | **Low Bandwidth Mode** | Décoché, sauf réseau faible |
| Input NDI vMix | **Increase Buffer Size** | Décoché ; coché si le Wi-Fi est instable (environ 5 images de délai en plus) |"""},
    latency={"en": """- 5 GHz Wi-Fi, PC wired to the router, phone plugged in and cool.
- Photos and PDF need much less bandwidth than the screen or the camera.
- Android on a weak network: a vMix **Web Browser** input with the [Web Viewer](/en/ndi-screenshare/web-viewer/) link is lighter.""",
             "fr": """- Wi-Fi 5 GHz, PC en câble sur la box, téléphone branché et au frais.
- Photos et PDF demandent bien moins de débit que l'écran ou la caméra.
- Android sur un réseau faible : un input **Web Browser** de vMix avec le lien [Web Viewer](/fr/ndi-screenshare/web-viewer/) est plus léger."""},
    trouble={"en": f"""**No source in NDI / Desktop Capture**: sharing started; same Wi-Fi without client isolation or VPN; iPhone/iPad **Local Network** allowed for ScreenShare; vMix allowed on **private networks** and the network set as **Private**; if discovery (mDNS) is blocked, add the phone's IP in **NDI Access Manager → Remote Sources** ([NDI Tools]({NDI_TOOLS})) and restart vMix.

**Stutter**: 5 GHz or cable, **Increase Buffer Size**, less traffic on the Wi-Fi.

**No sound**: the input's audio is on in vMix; see the sound checks in [Troubleshooting](/en/ndi-screenshare/troubleshooting/#no-sound).""",
             "fr": f"""**Aucune source dans NDI / Desktop Capture** : partage lancé ; même Wi-Fi sans isolation des clients ni VPN ; iPhone/iPad : **Réseau local** autorisé pour ScreenShare ; vMix autorisé sur les **réseaux privés** et réseau réglé en **Privé** ; si la découverte (mDNS) est bloquée, ajoutez l'IP du téléphone dans **NDI Access Manager → Remote Sources** ([NDI Tools]({NDI_TOOLS})) et redémarrez vMix.

**Saccades** : 5 GHz ou câble, **Increase Buffer Size**, moins de trafic sur le Wi-Fi.

**Pas de son** : l'audio de l'input est activé dans vMix ; voir les vérifications du son dans [Dépannage](/fr/ndi-screenshare/troubleshooting/#pas-de-son)."""},
))
