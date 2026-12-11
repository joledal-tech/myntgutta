# Myntgutta — Norsk Myntplattform (Web & Mobil PWA)

Klikkbar v1-plattform for **Myntgutta** (Jøran, Arve & TG) med 5 hovedseksjoner, 14 norske referanseserier (1874–2026), alle 6 fangstmetoder, live bytte-radar, Junior *Oppdag & Lær*, forsikringsrapport, hartberger-etiketter, edelmetall-kalkulator og offline PWA-støtte.

## Hovedfiler
- [`src/app.template.html`](src/app.template.html) — Kildefil for hele 5-seksjonsplattformen
- [`scripts/build.py`](scripts/build.py) — Bygger [`prototype.html`](prototype.html) og Antigravity-artefaktet med ekte bilder fra [`index.html`](index.html)
- [`prototype.html`](prototype.html) — Frittstående web- og mobilapp (PWA)
- [`manifest.json`](manifest.json), [`icon.svg`](icon.svg), [`sw.js`](sw.js) — Installerbar PWA og offline messemodus
- [`api/analyze-coin.js`](api/analyze-coin.js) & [`vercel.json`](vercel.json) — Sikker Gemini AI-backend for enkeltmynter (`single`) + `edgeNote` og brett (`batch`)
- [`verksted.html`](verksted.html) — Interaktivt produktverksted

## Bygg etter endringer
```bash
python3 scripts/build.py
```

## Deploy til Vercel (for live nøkkelfri Gemini AI)
1. Push til GitHub (`git push`) og importer repoet på [vercel.com](https://vercel.com).
2. Legg til Environment Variable i Vercel Project Settings:
   - `GEMINI_API_KEY` = din Google AI Studio API-nøkkel
3. Åpne direkte med startskjerm («Se som Junior / Samler / Proff») eller rett til et valgt nivå med `?tier=`:
   - Startskjerm: `/prototype.html`
   - Arve (Web / Samler): `/prototype.html?user=arve&view=web&tier=samler`
   - TG (Web / Proff): `/prototype.html?user=tg&view=web&tier=proff`
   - Jøran (Mobil / Junior): `/prototype.html?user=joran&view=mobile&tier=junior`
