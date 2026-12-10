# Stream Studio Docs

Documentation site for Stream Studio apps, served at <https://docs.stream.studio>.
Built with [Astro](https://astro.build) + [Starlight](https://starlight.astro.build).

## Commands

| Command           | Action                                              |
| ----------------- | --------------------------------------------------- |
| `npm install`     | Install dependencies                                |
| `npm run dev`     | Local dev server at `localhost:4321`                |
| `npm run build`   | Build to `./dist/` (fails on broken internal links) |
| `npm run preview` | Preview the build locally                           |

## Content

- Pages live in `src/content/docs/<locale>/`. English (`en`) is the source; `/` redirects to `/en/`.
- Locales: `en`, `fr`, `de`, `es`, `it`, `pt`, `ja`, `zh-cn`. A missing translation falls back to English.
  To translate a page, copy `src/content/docs/en/<path>` to `src/content/docs/<locale>/<path>` and translate it.
  Keep internal links pointing to the same locale (`/fr/ndi-camera/obs/`).
- Products are sidebar groups in `astro.config.mjs` (currently "NDI Camera").
- Screenshot placeholders are marked with `<!-- SCREENSHOT: ... -->` inside a `:::note[Screenshot]` block.
  Search for `SCREENSHOT:` to find them all.

## Deploy

`.github/workflows/deploy.yml` builds and deploys to GitHub Pages on every push to `main`.
`public/CNAME` sets the custom domain `docs.stream.studio`. In the repository settings,
set **Pages → Source** to **GitHub Actions**.
