# -*- coding: utf-8 -*-
"""Media to shoot for the NDI tutorials. One entry = one file (or one loop = mp4+webm+jpg).

kind: capture | loop
device: where Ludovic shoots it
size: placeholder size (WxH) — real captures can differ, pages use height:auto
fr_*: shooting instructions (French, for Ludovic)
alt / caption: published texts (en, fr)
"""

M = {}


def cap(id, device, size, shot, visible, annotate, alt, caption, optional=False, used_by=()):
    M[id] = dict(id=id, kind="capture", device=device, size=size, shot=shot, visible=visible,
                 annotate=annotate, alt=alt, caption=caption, optional=optional, used_by=list(used_by))


def loop(id, device, action, duration, start, alt, used_by=()):
    M[id] = dict(id=id, kind="loop", device=device, size="1280x720", action=action, duration=duration,
                 start=start, alt=alt, used_by=list(used_by))


# ---------------------------------------------------------------- shared OBS
cap("obs-01-ndi-source-in-menu", "Mac (OBS Studio, UI en anglais)", "1600x900",
    "Fenêtre OBS entière, thème sombre par défaut, scène vide nommée « Scene ».",
    "Dock Sources : menu « + » ouvert, l'entrée « NDI Source » visible dans la liste (preuve que DistroAV est installé).",
    "Cadre rouge autour de « NDI Source » + badge ① sur le bouton « + » du dock Sources.",
    {"en": "OBS Studio: the + menu of the Sources dock lists NDI Source once DistroAV is installed.",
     "fr": "OBS Studio : le menu + du dock Sources affiche NDI Source une fois DistroAV installé."},
    {"en": "After installing DistroAV and restarting OBS, NDI Source appears in the + menu.",
     "fr": "Après l'installation de DistroAV et le redémarrage d'OBS, NDI Source apparaît dans le menu +."},
    used_by=["nc-obs", "ss-obs"])

cap("obs-08-video-settings", "Mac (OBS Studio, UI en anglais)", "1600x900",
    "OBS → Settings → Video.",
    "Base (Canvas) Resolution 1920x1080, Output (Scaled) Resolution 1920x1080, Common FPS Values 30 (ou 25 si le téléphone est en 25 i/s).",
    "Cadres rouges sur les 3 champs, badges ①②③.",
    {"en": "OBS Studio Settings, Video tab: canvas and output at 1920x1080, frame rate matching the phone.",
     "fr": "Réglages d'OBS Studio, onglet Video : canevas et sortie en 1920x1080, images par seconde identiques au téléphone."},
    {"en": "Match OBS's frame rate to the phone's (30 fps, or 25 fps under 50 Hz lighting).",
     "fr": "Réglez OBS sur la même cadence que le téléphone (30 i/s, ou 25 i/s sous un éclairage 50 Hz)."},
    used_by=["nc-obs", "ss-obs"])

# ---------------------------------------------------------------- NDI Camera (phone side, shared OBS/vMix)
cap("nc-02-settings-iphone", "iPhone (NDI Camera iOS, langue EN puis FR)", "740x1600",
    "App ouverte → pastille engrenage « General settings ». Faire 2 captures : EN et FR (suffixe -fr).",
    "Champ « Device Name » renommé « iPhone – Cam 1 », section Resolution avec « 720p · recommended » coché, Video → Frame rate visible.",
    "Cadre sur Device Name (①), cadre sur 720p (②), cadre sur Frame rate (③).",
    {"en": "NDI Camera on iPhone, General settings: Device Name, Resolution 720p and Frame rate.",
     "fr": "NDI Camera sur iPhone, Réglages : Nom de l'appareil, Résolution 720p et Images par seconde."},
    {"en": "Give the phone a clear name: it is the name you will pick in your software.",
     "fr": "Donnez un nom clair au téléphone : c'est ce nom que vous choisirez dans votre logiciel."},
    used_by=["nc-obs", "nc-vmix"])

cap("nc-02-settings-android", "Android (NDI Camera Android 2.2, langue EN)", "740x1600",
    "App ouverte → panneau « Settings ».",
    "« Device name » renommé « Pixel – Cam 2 », Resolution « 720p · recommended », Video → Frame rate.",
    "Mêmes cadres que la version iPhone (①②③).",
    {"en": "NDI Camera on Android, Settings: Device name, Resolution 720p and Frame rate.",
     "fr": "NDI Camera sur Android, Réglages : Nom de l'appareil, Résolution 720p et Images par seconde."},
    {"en": "On Android, the same settings are in the Settings panel.",
     "fr": "Sur Android, les mêmes réglages sont dans le panneau Réglages."},
    optional=True, used_by=["nc-obs"])

cap("nc-03-live-iphone", "iPhone (NDI Camera iOS), paysage", "1600x740",
    "Écran principal en paysage, live lancé, AUCUN récepteur encore connecté.",
    "Badge en haut à gauche « LIVE · iPhone – Cam 1 », pastille réseau, bouton Live rouge en bas.",
    "Badge ① sur le bouton Live, cadre ② autour du badge LIVE + nom.",
    {"en": "NDI Camera on iPhone during the live: the LIVE badge shows the camera name.",
     "fr": "NDI Camera sur iPhone pendant le live : le badge LIVE affiche le nom de la caméra."},
    {"en": "Tap Live: your computer can only see the phone while it is live.",
     "fr": "Touchez Live : l'ordinateur ne voit le téléphone que pendant le live."},
    used_by=["nc-obs", "nc-vmix"])

# ---------------------------------------------------------------- NDI Camera × OBS
cap("nc-obs-04-create-source", "Mac (OBS Studio, UI en anglais)", "1600x900",
    "Après « + » → « NDI Source » : la petite fenêtre « Create/Select Source ».",
    "« Create new » coché, nom saisi « iPhone – Cam 1 », « Make source visible » coché, bouton OK.",
    "Cadre ① sur le champ nom, flèche ② vers OK.",
    {"en": "OBS Studio: naming the new NDI Source before clicking OK.",
     "fr": "OBS Studio : nommer la nouvelle NDI Source avant de cliquer sur OK."},
    {"en": "Name the source after the camera, for example « iPhone – Cam 1 ».",
     "fr": "Nommez la source comme la caméra, par exemple « iPhone – Cam 1 »."},
    used_by=["nc-obs"])

cap("nc-obs-05-source-name", "Mac (OBS Studio, UI en anglais)", "1600x900",
    "Fenêtre Properties de la NDI Source, liste « Source name » DÉPLIÉE.",
    "L'entrée « … (iPhone – Cam 1) » surlignée ; l'aperçu en haut de la fenêtre montre déjà l'image.",
    "Cadre ① sur « Source name », cadre ② sur l'entrée du téléphone. Flouter le nom réseau du Mac s'il est personnel.",
    {"en": "OBS Studio NDI Source properties: the phone selected in the Source name list.",
     "fr": "Propriétés de la NDI Source dans OBS Studio : le téléphone choisi dans la liste Source name."},
    {"en": "The list shows « NETWORK-NAME (camera name) »: pick the one with your camera name.",
     "fr": "La liste affiche « NOM-RÉSEAU (nom de la caméra) » : choisissez celle qui porte le nom de votre caméra."},
    used_by=["nc-obs"])

loop("nc-obs-loop-select-source", "Mac (EasyScreenRecord, zone recadrée sur la fenêtre Properties)",
     "Fenêtre Properties ouverte → clic sur « Source name » → la liste se déplie → clic sur « … (iPhone – Cam 1) » → l'image du téléphone apparaît dans l'aperçu → clic sur OK. Souris lente, pas de mouvement inutile.",
     "7 s", "0 s après l'ouverture de la fenêtre",
     {"en": "Animation: in the NDI Source properties, open Source name, pick the phone, the picture appears, click OK.",
      "fr": "Animation : dans les propriétés de la NDI Source, ouvrir Source name, choisir le téléphone, l'image apparaît, cliquer sur OK."},
     used_by=["nc-obs"])

cap("nc-obs-06-in-scene", "Mac (OBS Studio) + iPhone posé devant une scène réelle", "1600x900",
    "OBS avec l'image du téléphone ajustée plein cadre (Transform → Fit to screen).",
    "Image nette de la scène filmée, source « iPhone – Cam 1 » sélectionnée dans le dock Sources.",
    "Cadre ① sur la source dans le dock, ② sur l'image. Pas de filigrane si version Pro (sinon le mentionner).",
    {"en": "OBS Studio showing the iPhone camera full frame in the scene.",
     "fr": "OBS Studio affiche la caméra de l'iPhone plein cadre dans la scène."},
    {"en": "Right-click the source → Transform → Fit to screen. On the phone, the badge shows « 1 connected ».",
     "fr": "Clic droit sur la source → Transform → Fit to screen. Sur le téléphone, le badge affiche « 1 connecté(s) »."},
    used_by=["nc-obs"])

cap("nc-obs-07-audio-mixer", "Mac (OBS Studio)", "1600x900",
    "Dock Audio Mixer pendant que quelqu'un parle près de l'iPhone.",
    "Vumètre de « iPhone – Cam 1 » qui bouge (vert/jaune), non muet ; menu ⋮ visible.",
    "Cadre ① sur la tranche audio de la source, flèche ② vers le menu ⋮ (Advanced Audio Properties).",
    {"en": "OBS Studio Audio Mixer: the iPhone's sound arrives with the NDI Source.",
     "fr": "Mixeur audio d'OBS Studio : le son de l'iPhone arrive avec la NDI Source."},
    {"en": "The sound comes with the NDI Source. Adjust Sync Offset in Advanced Audio Properties if needed.",
     "fr": "Le son arrive avec la NDI Source. Ajustez le décalage (Sync Offset) dans Advanced Audio Properties si besoin."},
    used_by=["nc-obs"])

# ---------------------------------------------------------------- NDI Camera × vMix
cap("nc-vmix-04-add-input", "PC Windows (vMix)", "1600x900",
    "Fenêtre principale de vMix, aucun input ou 1 input de test.",
    "Bouton « Add Input » en bas à gauche.",
    "Cadre + badge ① sur « Add Input ».",
    {"en": "vMix main window: the Add Input button at the bottom left.",
     "fr": "Fenêtre principale de vMix : le bouton Add Input en bas à gauche."},
    {"en": "Click Add Input at the bottom left.", "fr": "Cliquez sur Add Input en bas à gauche."},
    used_by=["nc-vmix"])

cap("nc-vmix-05-ndi-tab", "PC Windows (vMix)", "1600x900",
    "Fenêtre Input Select, onglet « NDI / Desktop Capture ».",
    "Vignette du téléphone « … (iPhone – Cam 1) » sélectionnée dans la liste, bouton OK.",
    "Badge ① sur l'onglet, cadre ② sur la vignette, flèche ③ vers OK.",
    {"en": "vMix Input Select window, NDI / Desktop Capture tab, with the phone selected.",
     "fr": "Fenêtre de sélection d'input de vMix, onglet NDI / Desktop Capture, avec le téléphone sélectionné."},
    {"en": "NDI sources are listed automatically with a thumbnail, grouped by device name.",
     "fr": "Les sources NDI apparaissent automatiquement avec une vignette, classées par nom d'appareil."},
    used_by=["nc-vmix"])

loop("nc-vmix-loop-add-input", "PC Windows (outil de capture d'écran, voir note)",
     "Clic « Add Input » → onglet « NDI / Desktop Capture » → clic sur la vignette du téléphone → OK → le nouvel input apparaît en bas avec l'image.",
     "8 s", "au clic sur Add Input",
     {"en": "Animation: Add Input, NDI / Desktop Capture tab, pick the phone, OK, the input appears.",
      "fr": "Animation : Add Input, onglet NDI / Desktop Capture, choisir le téléphone, OK, l'input apparaît."},
     used_by=["nc-vmix"])

cap("nc-vmix-06-tally-program", "PC Windows (vMix)", "1600x900",
    "L'input du téléphone envoyé en Program (Cut).",
    "Input téléphone avec bordure rouge dans vMix, image dans la fenêtre Output.",
    "Cadre ① sur l'input en Program.",
    {"en": "vMix: the phone input is on Program (red).",
     "fr": "vMix : l'input du téléphone est au Program (rouge)."},
    {"en": "Put the input in Preview (green) or Program (red): the phone shows the same color.",
     "fr": "Mettez l'input en Preview (vert) ou au Program (rouge) : le téléphone affiche la même couleur."},
    used_by=["nc-vmix"])

cap("nc-06-tally-iphone", "iPhone (NDI Camera iOS), paysage", "1600x740",
    "Capture iPhone pendant que vMix a l'input au Program.",
    "Bordure rouge autour de l'image + « On air » dans le badge.",
    "Flèche ① vers la bordure rouge, cadre ② sur « On air ».",
    {"en": "NDI Camera on iPhone with the red tally border and On air in the badge.",
     "fr": "NDI Camera sur iPhone avec la bordure rouge du tally et À l'antenne dans le badge."},
    {"en": "Red border: you are on air. Green border: you are in preview.",
     "fr": "Bordure rouge : vous êtes à l'antenne. Bordure verte : vous êtes en aperçu."},
    used_by=["nc-vmix"])

cap("nc-vmix-07-input-settings", "PC Windows (vMix)", "1600x900",
    "Réglages de l'input NDI (roue crantée de l'input ou clic droit).",
    "Options « Low Bandwidth Mode » et « Increase Buffer Size » visibles, décochées.",
    "Cadres ① et ② sur les 2 options. Noter dans la légende : à cocher seulement si besoin.",
    {"en": "vMix NDI input settings: Low Bandwidth Mode and Increase Buffer Size.",
     "fr": "Réglages de l'input NDI dans vMix : Low Bandwidth Mode et Increase Buffer Size."},
    {"en": "Leave both off by default. On unstable Wi-Fi, Increase Buffer Size adds about 5 frames of delay but smooths the picture.",
     "fr": "Laissez-les décochées par défaut. Sur un Wi-Fi instable, Increase Buffer Size ajoute environ 5 images de délai mais lisse l'image."},
    used_by=["nc-vmix"])

# ---------------------------------------------------------------- ScreenShare (phone side)
cap("ss-02-iphone-broadcast-sheet", "iPhone (ScreenShare iOS 2.1, langue EN puis FR)", "740x1600",
    "Tuile Screen → Start → feuille iOS « Screen Broadcast » (capture avec boutons latéral + volume).",
    "« ScreenShare » coché dans la liste, bouton Microphone (Off), bouton « Start Broadcast ».",
    "Badge ① sur ScreenShare, ② sur le micro (facultatif), ③ sur Start Broadcast.",
    {"en": "iOS broadcast sheet: ScreenShare selected, microphone button and Start Broadcast.",
     "fr": "Feuille de diffusion iOS : ScreenShare sélectionné, bouton micro et Démarrer la diffusion."},
    {"en": "On iPhone and iPad, choose ScreenShare in the iOS sheet, then Start Broadcast.",
     "fr": "Sur iPhone et iPad, choisissez ScreenShare dans la feuille iOS, puis Démarrer la diffusion."},
    used_by=["ss-obs", "ss-vmix"])

cap("ss-02-android-start", "Android (NDI ScreenShare 1.4, langue EN)", "740x1600",
    "Source « Screen » dans la barre du bas, avant de démarrer.",
    "Choix Portrait / Landscape, bouton « Start Streaming », carte « Add it in OBS ».",
    "Badge ① sur Screen, ② sur Landscape, ③ sur Start Streaming.",
    {"en": "NDI ScreenShare on Android: Screen source, Portrait or Landscape, Start Streaming.",
     "fr": "NDI ScreenShare sur Android : source Écran, Portrait ou Paysage, Démarrer la diffusion."},
    {"en": "On Android, choose the orientation, then tap Start Streaming.",
     "fr": "Sur Android, choisissez l'orientation, puis touchez Démarrer la diffusion."},
    used_by=["ss-obs", "ss-vmix"])

cap("ss-03-android-sound", "Android (NDI ScreenShare 1.4)", "740x1600",
    "1er démarrage : l'écran « Sound of your apps ».",
    "Boutons « Allow » et « Continue without sound ».",
    "Cadre ① sur Allow.",
    {"en": "NDI ScreenShare on Android explains Sound of your apps before the screen capture prompt.",
     "fr": "NDI ScreenShare sur Android explique Son de vos apps avant la demande de capture d'écran."},
    {"en": "Tap Allow to send the sound of your apps, then accept Android's screen capture prompt.",
     "fr": "Touchez Autoriser pour envoyer le son de vos apps, puis acceptez la demande de capture d'écran d'Android."},
    optional=True, used_by=["ss-obs"])

cap("ss-07-receivers", "iPhone (ScreenShare iOS) — ou Android", "740x1600",
    "Pendant la diffusion, OBS ou vMix connecté.",
    "« LIVE » et « NDI receivers : 1 » dans l'app.",
    "Cadre ① sur le compteur de récepteurs.",
    {"en": "ScreenShare while live: one NDI receiver connected.",
     "fr": "ScreenShare en direct : un récepteur NDI connecté."},
    {"en": "The app counts the NDI receivers: 1 means your software receives the picture.",
     "fr": "L'app compte les récepteurs NDI : 1 signifie que votre logiciel reçoit l'image."},
    used_by=["ss-obs", "ss-vmix"])

# ---------------------------------------------------------------- ScreenShare × OBS
cap("ss-obs-04-source-name", "Mac (OBS Studio, UI en anglais)", "1600x900",
    "Properties d'une nouvelle NDI Source nommée « Phone screen », liste « Source name » dépliée.",
    "Entrée « … (Screenshare) » (iPhone) — ou « … (Android Screen) » — surlignée.",
    "Cadre ① sur Source name, cadre ② sur l'entrée. Flouter les noms d'autres appareils du réseau.",
    {"en": "OBS Studio NDI Source properties: the phone's « (Screenshare) » source selected.",
     "fr": "Propriétés de la NDI Source dans OBS Studio : la source « (Screenshare) » du téléphone sélectionnée."},
    {"en": "iPhone/iPad: « DEVICE (Screenshare) ». Android: « DEVICE (Android Screen) ».",
     "fr": "iPhone/iPad : « APPAREIL (Screenshare) ». Android : « APPAREIL (Android Screen) »."},
    used_by=["ss-obs"])

loop("ss-obs-loop-select-source", "Mac (EasyScreenRecord, zone recadrée sur OBS)",
     "Dock Sources : « + » → « NDI Source » → OK → dans Properties, dérouler « Source name » → choisir « … (Screenshare) » → l'écran du téléphone apparaît → OK.",
     "9 s", "au clic sur +",
     {"en": "Animation: add an NDI Source in OBS and pick the phone's Screenshare source; the phone screen appears.",
      "fr": "Animation : ajouter une NDI Source dans OBS et choisir la source Screenshare du téléphone ; l'écran du téléphone apparaît."},
     used_by=["ss-obs"])

cap("ss-obs-05-layout", "Mac (OBS Studio)", "1600x900",
    "Scène OBS avec une slide/jeu en fond et l'écran du téléphone en PORTRAIT placé sur le côté.",
    "Poignées rouges de transformation autour de la source téléphone.",
    "Flèche ① vers la source téléphone, label « Transform → Fit to screen » ou placement manuel.",
    {"en": "OBS Studio scene with the phone screen in portrait placed on the right side.",
     "fr": "Scène OBS Studio avec l'écran du téléphone en portrait placé à droite."},
    {"en": "A portrait phone screen is narrow: place it on one side, or share in Landscape on Android.",
     "fr": "Un écran de téléphone en portrait est étroit : placez-le sur un côté, ou partagez en Paysage sur Android."},
    used_by=["ss-obs"])

# ---------------------------------------------------------------- ScreenShare × vMix
cap("ss-vmix-03-ndi-tab", "PC Windows (vMix)", "1600x900",
    "Add Input → onglet « NDI / Desktop Capture ».",
    "Vignette « … (Screenshare) » ou « … (Android Screen) » sélectionnée, bouton OK.",
    "Badge ① sur l'onglet, cadre ② sur la vignette, flèche ③ vers OK.",
    {"en": "vMix Input Select, NDI / Desktop Capture tab, with the phone's screen source selected.",
     "fr": "Sélection d'input vMix, onglet NDI / Desktop Capture, avec la source écran du téléphone sélectionnée."},
    {"en": "Pick « DEVICE (Screenshare) » (iPhone/iPad) or « DEVICE (Android Screen) ».",
     "fr": "Choisissez « APPAREIL (Screenshare) » (iPhone/iPad) ou « APPAREIL (Android Screen) »."},
    used_by=["ss-vmix"])

loop("ss-vmix-loop-add-input", "PC Windows (outil de capture d'écran, voir note)",
     "Add Input → onglet NDI / Desktop Capture → vignette « … (Screenshare) » → OK → l'input apparaît avec l'écran du téléphone.",
     "8 s", "au clic sur Add Input",
     {"en": "Animation: add the phone's screen as an NDI input in vMix.",
      "fr": "Animation : ajouter l'écran du téléphone comme input NDI dans vMix."},
     used_by=["ss-vmix"])

cap("ss-vmix-04-input", "PC Windows (vMix)", "1600x900",
    "L'input téléphone en Preview pendant que l'app envoie un PDF.",
    "Vignette de l'input avec la page PDF, fenêtre Preview.",
    "Cadre ① sur l'input ; label « Même input pour Écran / Caméra / Photos / PDF ».",
    {"en": "vMix with the phone input in Preview showing a PDF page sent by ScreenShare.",
     "fr": "vMix avec l'input du téléphone en Preview qui affiche une page PDF envoyée par ScreenShare."},
    {"en": "The NDI source stays the same whatever you share: Screen, Camera, Photos or PDF.",
     "fr": "La source NDI reste la même quoi que vous partagiez : Écran, Caméra, Photos ou PDF."},
    used_by=["ss-vmix"])
