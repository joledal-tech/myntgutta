# Myntgutta — Prosjektoppsett og arkitektur

## 1. Oversikt
**Myntgutta** er en norsk myntkatalog og samlerplattform bygget for Jøran, Arve og Thor-Gustav («TG»). Plattformen skiller strengt mellom tre brukernivåer (*Junior*, *Samler* og *Proff*), uten bruk av ordet «Amatør».

## 2. Arbeidssted og adskillelse av mapper
- **Lokal app-kodemappe (utenfor sky-synk):** `~/myntgutta-app`
  - All utvikling, bygging, lokal testing og publisering til GitHub skjer herfra.
- **Delt dokumentmappe (Google Drive `20 Myntgutta`):**
  - Inneholder kun dokumenter, møtenotater, råbilder, planer, `AGENTS.md` og `docs/` (aldri kildekode, `.git` eller byggefiler).

## 3. Filstruktur og beskyttede sider
- `src/app.template.html` — Kildefil for hele 5-seksjonsplattformen (redigeres her).
- `scripts/build.py` — Deterministisk byggeskript som injiserer ekte myntbilder fra `index.html`, validerer JavaScript med `node --check` og genererer `prototype.html` (støtter valgfritt `--artifact` / `MYNTGUTTA_ARTIFACT_PATH`).
- `prototype.html` — Generert, frittstående web- og mobilapp (PWA).
- `manifest.json`, `icon.svg`, `sw.js` — PWA-oppsett og offline-støtte.
- `api/analyze-coin.js` & `vercel.json` — Valgfri Vercel serverless-funksjon for Gemini AI-myntanalyse (`GEMINI_API_KEY`).
- `docs/` — Prosjekthukommelse, UX/UI-designmanual, møteanalyse, konseptforslag og testanalyser.
- **Beskyttede eksisterende sider (aldri slett eller overskriv):**
  - `index.html`
  - `verksted.html`
  - `tg/index.html`

## 4. Lokal utvikling og testing
- **Lokal port:** `3018` (reservert i `~/.gemini/GLOBAL_PORT_REGISTRY.md`).
- **Bygg etter endringer i `src/app.template.html` eller `scripts/build.py`:**
  ```bash
  python3 scripts/build.py
  ```
- **Start lokal forhåndsvisning (sidepanel-nettleser og mobil på lokalt Wi-Fi):**
  ```bash
  python3 -m http.server 3018 --bind 0.0.0.0
  ```
  Åpne `http://localhost:3018/prototype.html`.

## 5. Produksjon og eksterne lenker
- **GitHub-prosjekt:** https://github.com/joledal-tech/myntgutta (branch `main`, GitHub Pages publisert fra `/`)
- **Live web- og mobilapp (GitHub Pages):**
  - Startskjerm / app: https://joledal-tech.github.io/myntgutta/prototype.html
  - Direkte mobilvisning: https://joledal-tech.github.io/myntgutta/prototype.html?view=mobile
  - Bevart produktverksted: https://joledal-tech.github.io/myntgutta/verksted.html
  - Bevart TG-vurdering: https://joledal-tech.github.io/myntgutta/tg/index.html
  - Bevart katalog/bilderot: https://joledal-tech.github.io/myntgutta/index.html
- **Miljøvariabler (kun ved eventuell Vercel-deploy):** `GEMINI_API_KEY`.
