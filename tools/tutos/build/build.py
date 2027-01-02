# -*- coding: utf-8 -*-
"""Builds the NDI tutorials: docs pages (EN/FR), placeholders, annotation templates, review page, .txt scripts.
Run with /usr/bin/python3 (Pillow). Paths: DOCS = docs repo clone, OUT = review folder."""
import html
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
from media import M  # noqa: E402
from content import TUTOS  # noqa: E402
from scripts import YT  # noqa: E402

DOCS = sys.argv[1]
OUT = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
ANNOTATE = os.path.join(DOCS, "tools/tutos/annotate.py")
MAKE_LOOP = os.path.join(DOCS, "tools/tutos/make_loop.sh")
MEDIA_DIR = os.path.join(DOCS, "public/media/tutos")
SITE = "https://docs.stream.studio"
LANGS = ["en", "fr"]
# Phone captures showing app text: one file per language (FR page uses <id>-fr.jpg).
LOCALIZED = {"nc-02-settings-iphone", "nc-03-live-iphone", "nc-06-tally-iphone",
             "ss-02-iphone-broadcast-sheet", "ss-07-receivers"}
SOFTWARE_NAMES = {"ndi-camera": "Stream Studio NDI Camera", "ndi-screenshare": "ScreenShare NDI for OBS & vMix"}

os.makedirs(MEDIA_DIR, exist_ok=True)
os.makedirs(OUT, exist_ok=True)


def file_for(mid, lang):
    return f"{mid}-fr" if (lang == "fr" and mid in LOCALIZED) else mid


def wh(m):
    w, h = m["size"].split("x")
    return int(w), int(h)


# ------------------------------------------------------------------ docs pages
def figure_html(mid, lang):
    m = M[mid]
    base = f"/media/tutos/{file_for(mid, lang)}"
    w, h = wh(m)
    alt = html.escape(m["alt"][lang], quote=True)
    if m["kind"] == "capture":
        cap = html.escape(m["caption"][lang])
        maxw = "max-width:360px;" if h > w else ""
        return (f'<figure class="tuto-shot" id="media-{mid}">'
                f'<img src="{base}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async" '
                f'style="{maxw}width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)" />'
                f'<figcaption>{cap}</figcaption></figure>')
    label = {"en": "Animation", "fr": "Animation"}[lang]
    return (f'<figure class="tuto-loop" id="media-{mid}">'
            f'<video autoplay muted loop playsinline preload="metadata" poster="{base}.jpg" width="{w}" height="{h}" '
            f'aria-label="{alt}" style="width:100%;height:auto;border-radius:8px;border:1px solid var(--sl-color-gray-5)">'
            f'<source src="{base}.webm" type="video/webm" /><source src="{base}.mp4" type="video/mp4" /></video>'
            f'<figcaption>{label} · {html.escape(m["alt"][lang].split(": ", 1)[-1])}</figcaption></figure>')


def expand_media(text, lang):
    out = []
    for line in text.split("\n"):
        mm = re.fullmatch(r"\s*\[\[([a-z0-9-]+)\]\]\s*", line)
        if mm:
            out.append("")
            out.append(figure_html(mm.group(1), lang))
            out.append("")
        else:
            out.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def strip_md(s):
    s = re.sub(r"\[\[[^\]]+\]\]", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip()


def howto(t, lang):
    steps = []
    for i, st in enumerate(t["steps"], 1):
        imgs = re.findall(r"\[\[([a-z0-9-]+)\]\]", st["body"][lang])
        step = {"@type": "HowToStep", "position": i, "name": st["title"][lang],
                "text": strip_md(st["body"][lang])[:600]}
        caps = [x for x in imgs if M[x]["kind"] == "capture"]
        if caps:
            step["image"] = f"{SITE}/media/tutos/{file_for(caps[0], lang)}.jpg"
        steps.append(step)
    return {"@context": "https://schema.org", "@type": "HowTo", "name": t["title"][lang],
            "description": t["description"][lang], "inLanguage": lang, "totalTime": t["time"],
            "tool": [{"@type": "HowToTool", "name": n} for n in t["tools"]], "step": steps}


L10N = {
    "en": dict(before="Before you start", steps="Steps", settings="Recommended settings", latency="Delay and smoothness",
               trouble="Troubleshooting", video="Video tutorial",
               video_soon="The full video tutorial is coming soon.",
               other="Other ways", tm="NDI® is a registered trademark of Vizrt NDI AB."),
    "fr": dict(before="Avant de commencer", steps="Étapes", settings="Réglages conseillés", latency="Délai et fluidité",
               trouble="Dépannage", video="Vidéo du tuto",
               video_soon="La vidéo complète du tuto arrive bientôt.",
               other="Autres méthodes", tm="NDI® est une marque déposée de Vizrt NDI AB."),
}


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def page(t, lang):
    l = L10N[lang]
    ld = json.dumps(howto(t, lang), ensure_ascii=False, separators=(",", ":"))
    fm = ["---", f"title: {yaml_str(t['title'][lang])}", f"description: {yaml_str(t['description'][lang])}",
          "sidebar:", f"  label: {yaml_str(t['sidebar'][lang])}",
          "head:", "  - tag: script", "    attrs:", "      type: application/ld+json", f"    content: {yaml_str(ld)}",
          "---", ""]
    body = [t["intro"][lang], "",
            f":::note[{l['video']}]", l["video_soon"], f"<!-- YOUTUBE: youtube-{t['id']}-{lang} (embed here when published) -->", ":::", "",
            f"## {l['before']}", "", t["before"][lang], ""]
    for i, st in enumerate(t["steps"], 1):
        body += [f"## {i}. {st['title'][lang]}", "", expand_media(st["body"][lang], lang), ""]
    body += [f"## {l['settings']}", "", expand_media(t["settings"][lang], lang), "",
             f"## {l['latency']}", "", t["latency"][lang], "",
             f"## {l['trouble']}", "", t["trouble"][lang], "", "---", "", l["tm"], ""]
    return "\n".join(fm + body)


written = []
for t in TUTOS:
    for lang in LANGS:
        p = os.path.join(DOCS, "src/content/docs", lang, t["app"], t["slug"] + ".md")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(page(t, lang))
        written.append(p)

# ------------------------------------------------------------------ placeholders + annotation templates
ann_dir = os.path.join(DOCS, "tools/tutos/annotations")
os.makedirs(ann_dir, exist_ok=True)
for mid, m in M.items():
    langs = ["en", "fr"] if mid in LOCALIZED else ["en"]
    if m["kind"] == "capture":
        for lang in langs:
            out = os.path.join(MEDIA_DIR, file_for(mid, lang) + ".jpg")
            label = f"{file_for(mid, lang)} · À TOURNER / TO SHOOT · {m['device']}"
            subprocess.run(["/usr/bin/python3", ANNOTATE, label, "-o", out, "--placeholder", m["size"]], check=True)
        spec = {"_todo": "Replace the example coordinates (relative 0-1) with the real positions; see media list: " + m["annotate"],
                "units": "relative", "color": "#FF3B30",
                "items": [{"type": "box", "rect": [0.30, 0.30, 0.40, 0.12]},
                          {"type": "badge", "at": [0.30, 0.30], "n": 1},
                          {"type": "arrow", "from": [0.85, 0.75], "to": [0.72, 0.44]}]}
        p = os.path.join(ann_dir, mid + ".json")
        if not os.path.exists(p):
            with open(p, "w", encoding="utf-8") as fh:
                json.dump(spec, fh, ensure_ascii=False, indent=2)

# loop placeholders: 3 Pillow frames -> slideshow -> make_loop.sh (also tests the script)
tmp = os.path.join(OUT, "_tmp")
os.makedirs(tmp, exist_ok=True)
for mid, m in M.items():
    if m["kind"] != "loop":
        continue
    if os.path.exists(os.path.join(MEDIA_DIR, mid + ".webm")):
        continue
    frames = []
    for i, txt in enumerate(["1 / 3", "2 / 3", "3 / 3"]):
        f = os.path.join(tmp, f"{mid}-{i}.png")
        subprocess.run(["/usr/bin/python3", ANNOTATE, f"{mid} · BOUCLE À TOURNER / LOOP TO SHOOT · {txt}", "-o", f,
                        "--placeholder", "1280x720", "--width", "1280"], check=True)
        frames.append(f)
    src = os.path.join(tmp, mid + ".mp4")
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    for f in frames:
        args += ["-loop", "1", "-t", "2", "-i", f]
    args += ["-filter_complex", "[0:v][1:v][2:v]concat=n=3:v=1:a=0,format=yuv420p", "-r", "30", src]
    subprocess.run(args, check=True)
    subprocess.run(["bash", MAKE_LOOP, src, os.path.join(MEDIA_DIR, mid), "0", "6"], check=True)

print("\n".join(written))
