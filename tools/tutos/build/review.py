# -*- coding: utf-8 -*-
"""Review page for Ludovic: plans, texts, printable shot list, YouTube scripts (copy buttons + .txt)."""
import html
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
from media import M  # noqa: E402
from content import TUTOS  # noqa: E402
from scripts import YT  # noqa: E402

DOCS, OUT, PR_URL = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "")
os.makedirs(os.path.join(OUT, "scripts"), exist_ok=True)
E = html.escape
LOCALIZED = {"nc-02-settings-iphone", "nc-03-live-iphone", "nc-06-tally-iphone", "ss-02-iphone-broadcast-sheet", "ss-07-receivers"}
NAMES = {"nc-obs": "NDI Camera × OBS Studio", "nc-vmix": "NDI Camera × vMix",
         "ss-obs": "ScreenShare × OBS Studio", "ss-vmix": "ScreenShare × vMix"}


def md(s):
    """Minimal markdown -> HTML for our own texts (lists, bold, code, links, tables, media markers)."""
    out, in_ul, in_ol, table = [], False, False, []

    def inline(t):
        t = E(t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
        t = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", t)
        t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2) if m.group(2).startswith("http") else "https://docs.stream.studio" + m.group(2)}">{m.group(1)}</a>', t)
        return t

    def close():
        nonlocal in_ul, in_ol, table
        if in_ul: out.append("</ul>"); in_ul = False
        if in_ol: out.append("</ol>"); in_ol = False
        if table:
            rows = [r for r in table if not re.fullmatch(r"\|[-| ]+\|", r)]
            out.append("<table>" + "".join(
                "<tr>" + "".join(f"<{'th' if i == 0 else 'td'}>{inline(c.strip())}</{'th' if i == 0 else 'td'}>" for c in r.strip("|").split("|")) + "</tr>"
                for i, r in enumerate(rows)) + "</table>")
            table = []

    for line in s.split("\n"):
        m = re.fullmatch(r"\s*\[\[([a-z0-9-]+)\]\]\s*", line)
        if m:
            close(); mid = m.group(1)
            out.append(f'<div class="media {M[mid]["kind"]}">{"🎞 Boucle" if M[mid]["kind"] == "loop" else "📷 Capture"} <a href="#shot-{mid}">{mid}</a></div>')
        elif line.startswith("|"):
            table.append(line)
        elif re.match(r"\s*- ", line):
            if table: close()
            if not in_ul: close(); out.append("<ul>"); in_ul = True
            out.append(f"<li>{inline(line.strip()[2:])}</li>")
        elif re.match(r"\s*\d+\. ", line):
            if not in_ol: close(); out.append("<ol>"); in_ol = True
            out.append(f"<li>{inline(re.sub(r'^\s*\d+\. ', '', line))}</li>")
        elif line.strip() == "":
            close()
        else:
            close(); out.append(f"<p>{inline(line)}</p>")
    close()
    return "\n".join(out)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ------------------------------------------------------------------ .txt scripts
txt_links = {}
for tid, langs in YT.items():
    for lang, d in langs.items():
        fn = f"scripts/{tid}-{lang}.txt"
        with open(os.path.join(OUT, fn), "w", encoding="utf-8") as fh:
            fh.write(d["script"].strip() + "\n")
        fn2 = f"scripts/{tid}-{lang}-youtube.txt"
        with open(os.path.join(OUT, fn2), "w", encoding="utf-8") as fh:
            fh.write(d["title"] + "\n\n" + d["description"].strip() + "\n\nChapitres / Chapters\n" + "\n".join(d["chapters"]) + "\n")
        txt_links[(tid, lang)] = (fn, fn2)

# tools copy
tdir = os.path.join(OUT, "outils")
if os.path.exists(tdir):
    shutil.rmtree(tdir)
shutil.copytree(os.path.join(DOCS, "tools/tutos"), tdir)

# ------------------------------------------------------------------ counts
def media_of(tid):
    return [m for m in M.values() if tid in m["used_by"]]


def new_for(tid):
    """Media first needed by this tuto (in TUTOS order) — to avoid double counting in the shot list."""
    order = [t["id"] for t in TUTOS]
    return [m for m in media_of(tid) if order.index(min(m["used_by"], key=order.index)) == order.index(tid)]


counts = {}
for t in TUTOS:
    caps = [m for m in new_for(t["id"]) if m["kind"] == "capture"]
    files = sum(2 if m["id"] in LOCALIZED else 1 for m in caps)
    counts[t["id"]] = dict(
        all_caps=len([m for m in media_of(t["id"]) if m["kind"] == "capture"]),
        new_caps=len(caps), new_files=files, opt=len([m for m in caps if m["optional"]]),
        loops=len([m for m in new_for(t["id"]) if m["kind"] == "loop"]))

# ------------------------------------------------------------------ page
H = []
H.append("""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tutos NDI × OBS / vMix — plan, textes, tournage (02/01/2027)</title>
<style>
:root{--b:#1a1d24;--p:#242833;--t:#e8eaf0;--m:#9aa3b5;--a:#7aa2ff;--r:#ff5a4e;--g:#3ecf8e}
*{box-sizing:border-box}body{margin:0;font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif;background:var(--b);color:var(--t)}
main{max-width:1100px;margin:0 auto;padding:24px 20px 80px}h1{font-size:26px;margin:.2em 0}h2{margin-top:2.2em;border-bottom:1px solid #3a4050;padding-bottom:6px}
h3{margin-top:1.6em}a{color:var(--a)}code{background:#11141a;padding:1px 5px;border-radius:4px;font-size:13px}
.card{background:var(--p);border-radius:10px;padding:14px 18px;margin:12px 0}.muted{color:var(--m)}
nav.toc{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}nav.toc a{background:var(--p);padding:6px 10px;border-radius:8px;text-decoration:none}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:14px}th,td{border:1px solid #3a4050;padding:6px 8px;text-align:left;vertical-align:top}th{background:#2d3240}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:800px){.cols{grid-template-columns:1fr}}
.media{display:inline-block;margin:4px 0;padding:3px 8px;border-radius:6px;background:#11141a;font-size:13px}.media.loop{border:1px solid var(--r)}
.kpi{display:flex;gap:12px;flex-wrap:wrap}.kpi div{background:var(--p);border-radius:10px;padding:10px 14px;min-width:170px}.kpi b{font-size:22px;display:block}
pre.script{white-space:pre-wrap;background:#11141a;padding:14px;border-radius:8px;font:15px/1.6 Georgia,serif;max-height:420px;overflow:auto}
button.copy{background:var(--a);color:#0b1020;border:0;border-radius:6px;padding:6px 12px;font-weight:600;cursor:pointer}
.warn{border-left:4px solid #f5a623}.ok{border-left:4px solid var(--g)}
.shot td:first-child{white-space:nowrap;font-family:ui-monospace,Menlo,monospace;font-size:12px}
.check{width:18px;height:18px;border:2px solid var(--m);border-radius:4px;display:inline-block}
details summary{cursor:pointer;font-weight:600}
@media print{body{background:#fff;color:#000}main{max-width:none}.noprint,nav.toc,.cols,pre.script,details{display:none!important}
 #tournage{display:block!important}h2{page-break-before:auto}.card{background:#fff;border:1px solid #999}th{background:#eee}a{color:#000}code{background:#eee;color:#000}.shot td:first-child{white-space:normal;word-break:break-all;width:22%}
 .printonly{display:block!important}body>main>*:not(#tournage):not(h1){display:none}}
</style></head><body><main>""")
H.append(f"""<h1>Tutos NDI × OBS Studio / vMix — NDI Camera et ScreenShare</h1>
<p class="muted">Préparé le 02/01/2027 · textes FR + EN prêts à publier · médias à tourner avec EasyScreenRecord · rien déployé, rien fusionné.</p>
<nav class="toc"><a href="#resume">Résumé</a><a href="#format">Format</a>{''.join(f'<a href="#{t["id"]}">{NAMES[t["id"]]}</a>' for t in TUTOS)}<a href="#tournage">Liste de tournage (imprimable)</a><a href="#youtube">Scripts YouTube</a><a href="#autres">Zoom/Teams, Wirecast, Streamlabs, CamDeck</a><a href="#outils">Outils</a><a href="#liens-app">Liens d'aide dans les apps</a><a href="#verifier">À vérifier</a></nav>""")

tot_files = sum(c["new_files"] for c in counts.values())
tot_loops = sum(c["loops"] for c in counts.values())
H.append(f"""<h2 id="resume">Résumé</h2>
<div class="kpi"><div><b>4</b>tutos (pages FR + EN)</div><div><b>{tot_files}</b>fichiers capture à tourner<br><span class="muted">dont {sum(c['opt'] for c in counts.values())} facultatifs</span></div><div><b>{tot_loops}</b>boucles 5–10 s</div><div><b>4 × 2</b>vidéos YouTube (FR, EN)</div></div>
<div class="card ok"><b>Site d'aide :</b> les pages vont dans <code>stream-studio/docs</code> (docs.stream.studio, Astro Starlight, 8 langues — les apps y pointent déjà). Branche <code>feature/tutos-ndi</code>{f' · <a href="{PR_URL}">PR</a>' if PR_URL else ''}, non fusionnée, non déployée. 4 nouvelles pages × EN/FR (les 6 autres langues retombent sur l'anglais) : <code>/ndi-camera/tutorial-obs/</code>, <code>/ndi-camera/tutorial-vmix/</code>, <code>/ndi-screenshare/tutorial-obs/</code>, <code>/ndi-screenshare/tutorial-vmix/</code> ; en tête de « Connecter votre logiciel » dans le menu ; encadré « Tuto pas à pas » ajouté sur les pages OBS/vMix existantes. Images et boucles = placeholders gris nommés comme la liste de tournage : il suffit de les remplacer par les vrais fichiers (même nom). Build Astro OK, validateur de liens OK.</div>
<div class="card warn"><b>Note :</b> le site <code>ndi-camera.app</code> (vitrine Firebase) n'a pas de pages d'aide : l'aide est sur docs.stream.studio. Le clone local de la vitrine est sur le SSD Studio, qui ne répondait plus ce matin (toute lecture bloquée) ; j'ai travaillé depuis GitHub.</div>""")

H.append("""<h2 id="format">Format (validé)</h2><div class="card"><ul>
<li>Une <b>capture annotée</b> par étape (cadre rouge, numéros, flèche) — script <code>annotate.py</code> + un JSON par capture.</li>
<li>Une <b>boucle muette</b> 5–10 s (MP4 H.264 + WebM VP9 ≤ 1,5 Mo, 720p, poster JPG) uniquement pour l'étape délicate : choisir le téléphone dans la liste des sources NDI (OBS) / Add Input → NDI (vMix). Balise <code>&lt;video autoplay muted loop playsinline poster&gt;</code>.</li>
<li>Une <b>vidéo YouTube</b> 2–4 min par couple app × logiciel, FR et EN (script prompteur ci-dessous, .txt importable dans EasyScreenRecord).</li>
<li>OBS filmé <b>en anglais</b> (les pages FR citent les menus anglais d'OBS). Pas de logo tiers en illustration principale ; noms en texte seulement.</li>
<li>Données structurées <b>HowTo</b> dans chaque page (valide, mais Google n'affiche plus ce rich result depuis 2023 : utile surtout pour les autres moteurs/IA). À la publication YouTube : ajouter l'intégration vidéo à l'emplacement <code>&lt;!-- YOUTUBE: … --&gt;</code>.</li></ul></div>""")

for t in TUTOS:
    c = counts[t["id"]]
    H.append(f'<h2 id="{t["id"]}">{NAMES[t["id"]]}</h2>')
    H.append(f'<p class="muted">Page : <a href="https://docs.stream.studio/fr/{t["app"]}/{t["slug"]}/">/fr/{t["app"]}/{t["slug"]}/</a> et /en/… (après fusion) · {c["all_caps"]} captures dans la page dont {c["new_caps"]} nouvelles pour ce tuto · {c["loops"]} boucle · 1 vidéo YouTube FR + 1 EN</p>')
    for lang in ("fr", "en"):
        secs = [("Intro", t["intro"][lang]), ("Avant de commencer" if lang == "fr" else "Before you start", t["before"][lang])]
        secs += [(f"{i}. {s['title'][lang]}", s["body"][lang]) for i, s in enumerate(t["steps"], 1)]
        secs += [("Réglages conseillés" if lang == "fr" else "Recommended settings", t["settings"][lang]),
                 ("Délai et fluidité" if lang == "fr" else "Delay and smoothness", t["latency"][lang]),
                 ("Dépannage" if lang == "fr" else "Troubleshooting", t["trouble"][lang])]
        body = "".join(f"<h3>{E(h)}</h3>{md(b)}" for h, b in secs)
        H.append(f'<details{" open" if lang == "fr" else ""}><summary>{"Texte FR" if lang == "fr" else "Text EN"} — {E(t["title"][lang])}</summary><div class="card">{body}</div></details>')

# shot list
H.append('<section id="tournage"><h2>Liste de tournage</h2><p class="muted">Imprimez cette page (Cmd+P) : seule la liste sort. Nom de fichier = nom exact à déposer dans <code>public/media/tutos/</code> (captures en PNG brut → <code>annotate.py</code> → JPG). Suffixe <code>-fr</code> = la même capture avec l\'app en français.</p>')
H.append("""<div class="card"><b>Préparation (une fois)</b><ul>
<li>Mac : OBS Studio ≥ 31.1.1 en anglais (Settings → General → Language: English), thème par défaut, DistroAV + NDI Runtime installés, scène vide « Scene ». Masquer le dock/barre de menus perso, fond d'écran neutre, Ne pas déranger.</li>
<li>PC Windows : vMix (version d'essai possible), même réseau. Outil de capture : EasyScreenRecord Windows n'est pas encore publié (PR #1) → Outil Capture d'écran de Windows (enregistrement vidéo) ou Xbox Game Bar, puis <code>make_loop.sh</code>.</li>
<li>Téléphones : iPhone avec NDI Camera + ScreenShare (version Pro pour éviter le filigrane, ou assumer le filigrane), Android avec NDI Camera 2.2 + NDI ScreenShare 1.4. Noms : « iPhone – Cam 1 », « Pixel – Cam 2 ». Batterie chargée, Ne pas déranger, heure 9:41 si possible.</li>
<li>Pas d'IP / e-mail / nom d'appareil perso visibles : flouter via <code>"blur"</code> dans le JSON d'annotation.</li>
<li>Boucles : EasyScreenRecord Mac, zone recadrée sur la fenêtre utile, souris lente, 2 s de marge avant/après ; puis <code>make_loop.sh brut.mov public/media/tutos/&lt;nom&gt; &lt;début&gt; &lt;durée&gt;</code>.</li></ul></div>""")
done = set()
for t in TUTOS:
    c = counts[t["id"]]
    H.append(f'<h3>{NAMES[t["id"]]} — {c["new_files"]} fichier(s) capture{f" (dont {c["opt"]} facultatif)" if c["opt"] else ""} + {c["loops"]} boucle + vidéo YouTube</h3>')
    rows = []
    for m in media_of(t["id"]):
        if m["id"] in done:
            rows.append(f'<tr class="shot"><td>{m["id"]}</td><td colspan="4" class="muted">déjà tourné pour {NAMES[m["used_by"][0]]}</td><td></td></tr>')
            continue
        done.add(m["id"])
        names = f'{m["id"]}.jpg' + (f'<br>{m["id"]}-fr.jpg' if m["id"] in LOCALIZED else "") if m["kind"] == "capture" else f'{m["id"]}.mp4/.webm/.jpg'
        if m["kind"] == "capture":
            rows.append(f'<tr class="shot" id="shot-{m["id"]}"><td>{names}{" <i>(facultatif)</i>" if m["optional"] else ""}</td><td>📷 {E(m["device"])}</td><td>{E(m["shot"])}</td><td>{E(m["visible"])}</td><td>{E(m["annotate"])}</td><td><span class="check"></span></td></tr>')
        else:
            rows.append(f'<tr class="shot" id="shot-{m["id"]}"><td>{names}</td><td>🎞 {E(m["device"])}</td><td><b>Action :</b> {E(m["action"])}</td><td><b>Durée :</b> {m["duration"]} · départ {E(m["start"])}</td><td>Pas d\'annotation (muet, 720p)</td><td><span class="check"></span></td></tr>')
    yt = YT[t["id"]]
    rows.append(f'<tr class="shot"><td>youtube-{t["id"]}-fr / -en</td><td>🎬 Mac/PC + téléphone</td><td>Vidéo 2–4 min : face caméra pour l\'accroche (5–10 s), puis écran + téléphone (plan en insert). Prompteur : <a href="{txt_links[(t["id"], "fr")][0]}">FR .txt</a> · <a href="{txt_links[(t["id"], "en")][0]}">EN .txt</a></td><td>Chapitres : {E(" · ".join(yt["fr"]["chapters"]))}</td><td>Miniature : téléphone + écran du logiciel, texte court (« iPhone → OBS sans câble »)</td><td><span class="check"></span></td></tr>')
    H.append('<table><tr><th>Fichier</th><th>Appareil</th><th>Quoi filmer</th><th>Doit être visible</th><th>Annotation</th><th>✓</th></tr>' + "".join(rows) + "</table>")

# youtube
H.append('</section><h2 id="youtube">Scripts YouTube (prompteur) + titre, description, chapitres</h2><p class="muted">Chaque script fait 300–400 mots (≈ 2 min 30 à 3 min à débit normal). Les .txt s\'importent tels quels dans le prompteur d\'EasyScreenRecord. Remplacer « [liens à ajouter] » par les liens stores avant publication.</p>')
for t in TUTOS:
    H.append(f'<h3>{NAMES[t["id"]]}</h3><div class="cols">')
    for lang in ("fr", "en"):
        d = YT[t["id"]][lang]
        sid = f'{t["id"]}-{lang}'
        s_txt, y_txt = txt_links[(t["id"], lang)]
        H.append(f'''<div class="card"><p><b>{lang.upper()} · {len(d["script"].split())} mots</b> · <a href="{s_txt}" download>script .txt</a> · <a href="{y_txt}" download>titre+description .txt</a></p>
<p><b>Titre :</b> {E(d["title"])} <button class="copy" data-t="t-{sid}">Copier</button></p><textarea id="t-{sid}" hidden>{E(d["title"])}</textarea>
<details><summary>Description + chapitres</summary><pre class="script" id="d-{sid}">{E(d["description"].strip())}

{E(chr(10).join(d["chapters"]))}</pre><button class="copy" data-p="d-{sid}">Copier la description</button></details>
<p><button class="copy" data-p="s-{sid}">Copier le script</button></p><pre class="script" id="s-{sid}">{E(d["script"].strip())}</pre></div>''')
    H.append("</div>")

# other software (plan)
H.append("""<h2 id="autres">Plan des tutos suivants (textes courts, à vérifier avant rédaction)</h2>
<table><tr><th>Logiciel</th><th>App</th><th>Méthode</th><th>Étapes (plan)</th><th>À vérifier</th></tr>
<tr><td><b>Zoom / Teams / Meet</b></td><td>NDI Camera (ScreenShare possible)</td><td>NDI Tools gratuits (<a href="https://ndi.video/tools/">ndi.video/tools</a>) : webcam virtuelle. Sur ndi.video la liste des outils indique « Webcam Input » (Windows) et « Virtual Input » (Mac).</td><td>1. Installer NDI Tools · 2. Lancer le live · 3. Ouvrir l'outil webcam NDI et choisir le téléphone · 4. Dans Zoom/Teams/Meet, choisir la caméra NDI · 5. Son : micro de l'ordinateur ou périphérique audio NDI · Alternative sans NDI : OBS + Browser source + « Start Virtual Camera ».</td><td>Nom exact de la caméra virtuelle dans Zoom/Teams (les pages actuelles et l'app disent « NDI Webcam ») : à confirmer sur un PC et un Mac avec NDI Tools 6.4. « NDI in Teams » (sortie NDI de Teams) et Zoom NDI|HX out sont des fonctions de sortie, pas d'entrée ; pages Microsoft/Zoom non vérifiées (404/redirect).</td></tr>
<tr><td><b>Wirecast</b></td><td>les deux</td><td>NDI natif</td><td>1. Lancer le live/partage · 2. « + » sur une couche → source NDI · 3. Choisir le téléphone · 4. Tally : non documenté côté Wirecast.</td><td>Menu exact (la page NDI de Telestream renvoie 404) : vérifier dans Wirecast 16/17 avant d'écrire.</td></tr>
<tr><td><b>Streamlabs Desktop</b></td><td>les deux</td><td>Sûr : <b>Browser Source</b> avec <code>http://IP:8080</code> (NDI Camera) ou le lien Web Viewer (ScreenShare Android). NDI : à vérifier.</td><td>1. Lancer le live · 2. Sources → + → Browser Source → URL · 3. Largeur/hauteur selon la résolution · 4. Son : case de contrôle audio.</td><td>Support NDI de Streamlabs en 2027 (natif ou plugin) : aucune page officielle trouvée. ScreenShare iOS n'a pas de Web Viewer → NDI obligatoire.</td></tr>
<tr><td><b>CamDeck</b> (notre régie NDI, iPad/Android/Mac)</td><td>NDI Camera (+ ScreenShare)</td><td>Réception NDI native dans CamDeck</td><td>1. Même réseau · 2. Lancer le live NDI Camera · 3. Dans CamDeck, ajouter la source détectée · 4. Couper/mixer, sortie RTMP/SRT/NDI · 5. Multicam : un nom par téléphone. Argument : 100 % nos apps, cross-sell.</td><td>Noms de menus exacts de CamDeck 1.1 à relever dans l'app ; tally NDI Camera depuis CamDeck : à tester.</td></tr></table>""")

H.append(f"""<h2 id="outils">Outils (testés sur image et vidéo synthétiques)</h2><div class="card">
<p>Dans le dépôt docs (<code>tools/tutos/</code>) et copiés ici : <a href="outils/">outils/</a>.</p>
<ul><li><code>annotate.py</code> (Pillow ; sur ce Mac : <code>/usr/bin/python3</code>) : <code>/usr/bin/python3 tools/tutos/annotate.py brut.png tools/tutos/annotations/nc-obs-05-source-name.json -o public/media/tutos/nc-obs-05-source-name.jpg</code>. JSON : cadres, flèches, badges numérotés, étiquettes, flou de zones privées, recadrage, assombrissement hors cadres ; coordonnées en pixels ou relatives (0–1). Un gabarit par capture dans <code>annotations/</code> (coordonnées d'exemple à remplacer). Sortie JPEG 1600 px.</li>
<li><code>make_loop.sh</code> (ffmpeg) : <code>tools/tutos/make_loop.sh brut.mov public/media/tutos/nc-obs-loop-select-source 3.5 7 [w:h:x:y]</code> → MP4 H.264 + WebM VP9 sans son, 1280×720 max, faststart, poster JPG ; baisse la qualité automatiquement si > 1,5 Mo.</li>
<li>Test : capture synthétique 2880×1800 annotée (cadre, flèche, badge, étiquette, flou) ; vidéo 1080p60 12 s avec son → boucle 8 s 1280×720 : MP4 1 048 Ko, WebM 1 078 Ko, pas de piste audio, poster 42 Ko. Les 4 boucles placeholders du site ont été produites par ce script.</li></ul></div>""")

H.append("""<h2 id="liens-app">URLs d'aide codées dans les apps (non modifiées)</h2><table><tr><th>App (branche lue)</th><th>URLs</th><th>Remarque</th></tr>
<tr><td>NDI Camera Android (feat/no-ads-lifetime, 2.2)</td><td><code>docs.stream.studio/{lang}/ndi-camera/</code> + <code>obs/</code>, <code>vmix-wirecast-tricaster/</code>, <code>zoom-teams-meet/</code>, <code>rtsp-vlc/</code>, <code>troubleshooting/</code> (assistant : « Guide complet avec captures », « Toutes les étapes de dépannage ») ; DistroAV wiki Installation ; ndi.video/tools</td><td>« Guide complet avec captures » → page <code>obs/</code> : elle renvoie maintenant vers le tuto. Option plus tard : pointer l'assistant NDI directement sur <code>tutorial-obs/</code> / <code>tutorial-vmix/</code>.</td></tr>
<tr><td>NDI Camera iOS (feature/camera-pro)</td><td><code>DocsLink.url()</code> → <code>/{lang}/ndi-camera/</code>, <code>vmix-wirecast-tricaster</code>, <code>rtsp-vlc</code> ; DistroAV wiki ; ndi.video/tools</td><td>Code mort : <code>DataModel.showDocumentation()</code> ouvre <code>https://docs.stream.studio/ndicamera</code> → <b>404</b> (non appelé actuellement).</td></tr>
<tr><td>ScreenShare iOS (feature/sources-2.1)</td><td><code>/{lang}/ndi-screenshare/</code>, <code>obs/</code>, <code>vmix-wirecast/</code>, <code>troubleshooting/</code></td><td>« Full guide » → <code>obs/</code> (renvoie vers le tuto).</td></tr>
<tr><td>NDI ScreenShare Android (feature/sources-1.4)</td><td><code>/{lang}/ndi-screenshare/</code> + <code>obs/</code>, <code>vmix-wirecast/</code>, <code>web-viewer/</code>, <code>troubleshooting/</code></td><td>Réglages → « OBS and vMix guide » → accueil ScreenShare.</td></tr></table>""")

H.append("""<h2 id="verifier">Points à vérifier par Ludovic (pendant le tournage)</h2><div class="card warn"><ol>
<li><b>Nom de la source dans OBS</b> : le wiki DistroAV écrit « NDI Source » ; nos apps (NDI Camera iOS/Android, anciennes pages) écrivent « NDI™ Source ». Les tutos disent « NDI Source » → confirmer sur la capture obs-01 (si OBS affiche « NDI™ Source », je corrige les pages).</li>
<li><b>Propriétés de la NDI Source</b> : seules les sections « Bandwidth » et le mode « Normal (safe) » sont confirmées par le wiki. Vérifier les libellés exacts « Bandwidth » (valeur la plus haute par défaut ?) et « Latency mode » sur la capture.</li>
<li><b>Installation DistroAV</b> : 6.2.2 (oct. 2026), OBS ≥ 31.1.1, NDI Runtime 6 (README : 6.3+). Sur Mac le wiki conseille le tap Homebrew ; j'ai mis le .pkg en méthode principale (plus simple) — confirmer que le .pkg installe bien ou non le runtime.</li>
<li><b>vMix</b> : emplacement exact de « Low Bandwidth Mode » / « Increase Buffer Size » (réglages de l'input) et activation audio par défaut d'un input NDI.</li>
<li><b>Tally</b> NDI Camera avec vMix (bordure rouge/verte) : le vérifier en vrai pour la capture nc-06.</li>
<li><b>NDI Access Manager</b> : onglet « Remote Sources » (nos pages et l'app) vs « External Sources » (wiki DistroAV) → vérifier dans NDI Tools 6.4.</li>
<li><b>Nom affiché des sources</b> : format « NOM-RÉSEAU (nom de la caméra) » pour NDI Camera — confirmer sur iPhone et Android.</li>
<li><b>Assistant de connexion Android 2.2</b> (« Guide pas à pas ») : pas cité dans les tutos tant que la 2.2 n'est pas en production ; à ajouter après.</li>
<li>Filigrane : tourner avec les versions Pro (ou accepter le filigrane sur les captures).</li>
<li>YouTube : ajouter les liens stores dans les descriptions, puis l'ID vidéo dans les pages.</li></ol></div>
<p class="muted">Sources vérifiées : github.com/DistroAV/DistroAV (README, wiki Installation et Troubleshooting, release 6.2.2), obsproject.com (page plugin DistroAV), ndi.video/tools, vmix.com/help28 (NDINetworkDeviceInterface, NDIDesktopCapture). Non vérifiés (pages introuvables) : Wirecast, Streamlabs, NDI in Teams, Zoom NDI.</p>""")

H.append("""<script>document.querySelectorAll('button.copy').forEach(b=>b.onclick=()=>{const el=document.getElementById(b.dataset.p||b.dataset.t);const txt=b.dataset.t?el.value:el.innerText;navigator.clipboard.writeText(txt).then(()=>{const o=b.textContent;b.textContent='Copié ✓';setTimeout(()=>b.textContent=o,1500)})})</script></main></body></html>""")
with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(H))
print(counts)
