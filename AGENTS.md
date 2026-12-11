# Myntgutta — Agentinstruksjoner

## Arbeidsmappe og publisering

- **Lokal app-kodemappe (utenfor sky-synk):** `~/myntgutta-app` (koblet til `https://github.com/joledal-tech/myntgutta`, branch `main`).
  - Hold alltid app-kode, `.git` og byggefiler adskilt fra den delte Google Drive-mappen (`20 Myntgutta`) slik at sky-synk ikke skaper konflikter.
- **Lokal testserver for sidepanel-nettleser og mobil (Wi-Fi):** Port `3018` (`python3 -m http.server 3018 --bind 0.0.0.0`).
  - Åpne `http://localhost:3018/prototype.html` under testing og kontroller uten JavaScript-feil.
- **Live web- og mobillenke (GitHub Pages):** `https://joledal-tech.github.io/myntgutta/prototype.html` (direkte mobilvisning: `https://joledal-tech.github.io/myntgutta/prototype.html?view=mobile`).

---

## Arbeidsregler

1. **Les kontekst først:** Les [`docs/PROSJEKTHUKOMMELSE.md`](docs/PROSJEKTHUKOMMELSE.md) og [`docs/ux_ui_designmanual.md`](docs/ux_ui_designmanual.md) før du gjør produkt-, UX/UI- eller arkitekturendringer.
2. **Språk & kommunikasjon med Jøran:**
   - Skriv **alltid på vanlig, tydelig norsk uten teknisk sjargong** (unngå ord som `git`, `push`, `branch`, `repo`, `CLI`, `commit` og lignende med mindre brukeren spør direkte).
   - Gjett **aldri** på eksakte menynavn eller knappetekster i apper du ikke ser på skjermen.
3. **Full autonomi på bygging, testing og publisering:**
   - Jøran skal slippe manuelle tekniske steg. Etter endringer i [`src/app.template.html`](src/app.template.html) eller [`scripts/build.py`](scripts/build.py):
     1. Kjør `python3 scripts/build.py` for å regenerere [`prototype.html`](prototype.html).
     2. Test appen lokalt på port `3018` i nettleser / automatisk test uten JavaScript-feil (`console.error` / `pageerror`).
     3. Commit og push automatisk til `main` på `joledal-tech/myntgutta`, og verifiser at live GitHub Pages (`https://joledal-tech.github.io/myntgutta/prototype.html`) er oppdatert og svarer med HTTP 200 før du svarer Jøran med ferdige lenker.
     4. Ved forespørsel oppdateres også Google Drive-filen `Myntgutta_v1_Prototype.html` (`12eZgK1zE-32HsUyidIJIcVbbg5kWaKT8`) in-place.
4. **Faste produkt- og designregler:**
   - **Bevar eksisterende sider:** Aldri slett eller overskriv [`index.html`](index.html), [`verksted.html`](verksted.html) eller [`tg/index.html`](tg/index.html).
   - **Tre adskilte nivåer uten nivåstøy:** Startskjerm velger *Se som Junior / Samler / Proff*; oppgradering skjer kun på *Min side* — ingen nivåknapper i topplinjen. Bruk **aldri** ordet «Amatør» (det heter **Samler**).
   - **Junior-sikkerhet:** 0 NOK-priser (aldri beløp i `kr`), ingen kjøp/salg/annonser, ingen daglige streaks, vennlige tilstandsord (*Skinnende / Litt brukt / Godt brukt*), og kun de 3 enkle registreringsmetodene.
   - **UX/UI & tilgjengelighet:** Følg WCAG 2.2 AA/AAA-paletten i [`docs/ux_ui_designmanual.md`](docs/ux_ui_designmanual.md) (kalkpapir/skifer, myntscene `.coin-stage`, proof-ring, ærlig AI-usikkerhetsspenn, `Ikke vurdert` i stedet for `0 kr`, synlige privat-lås og BankID-skjold).
