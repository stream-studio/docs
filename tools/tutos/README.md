# NDI tutorials — media tools

Pages: `src/content/docs/{en,fr}/ndi-camera/tutorial-{obs,vmix}.md` and `.../ndi-screenshare/tutorial-{obs,vmix}.md`.
Media: `public/media/tutos/` — the files there are grey placeholders named after the shot list.
Replace each one with the real file (same name) and rebuild nothing else.

- `annotate.py` — arrows / boxes / numbered badges / labels / blur from a JSON file (`annotations/<id>.json`).
  `/usr/bin/python3 tools/tutos/annotate.py raw.png tools/tutos/annotations/<id>.json -o public/media/tutos/<id>.jpg`
- `make_loop.sh` — screen recording → silent loop MP4 (H.264) + WebM (VP9) ≤ 1.5 MB, 720p, + JPG poster.
  `tools/tutos/make_loop.sh raw.mov public/media/tutos/<loop-id> <start_s> <duration_s> [w:h:x:y]`
- `build/` — sources of the texts (EN/FR), media list and YouTube scripts. `python3 tools/tutos/build/build.py . <review-dir>`
  regenerates the 8 pages (it overwrites them: edit `build/content.py`, not the .md, or stop using the generator).
