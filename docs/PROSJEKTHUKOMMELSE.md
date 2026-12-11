# Prosjekthukommelse – Myntgutta Norge v1

Dette dokumentet samler hele bakgrunnen, teamet, beslutningene, arkitekturen og ressursene fra oppstartssamtalene (2.–11. desember 2026), slik at alle fremtidige samtaler og agenter kan fortsette sømløst uten at noe må forklares på nytt.

---

## 1. Team, roller & testprofiler

| Person | E-post / konto | Rolle i prosjektet | Standard testprofil i appen |
|---|---|---|---|
| **Jøran Ledal** | `joledal@gmail.com` · GitHub: `joledal-tech` | Teknologi, produktarkitektur og styring (ønsker kommunikasjon på vanlig norsk uten teknisk sjargong) | **Junior** (testprofil for barne-/ungdomsopplevelse — kan bytte nivå fritt) |
| **Arve Kvalvik** | `arve.ynwa@gmail.com` | Domenekspert, samler og opphavsmann til *Myntarkiv 5.0* | **Samler** (hobbysamler, 16 ekte norske mynter fotografert fra egen samling) |
| **Thor-Gustav «TG» Allum** | `thallum67@gmail.com` | Sparringspartner, testing og koordinering | **Proff** (inkl. TG-spesifikke mynter og avansert gradering/smelteverdi) |

---

## 2. Kjernevisjon og produktbeslutninger (fra 74 min møte + videre arbeid)

1. **Database og samleoversikt først — ikke «skann og gjett»:**
   - I motsetning til apper som *CoinSnap* (aggressiv betalingsmur og vilt oppblåste priser) setter Myntgutta **katalogoversikt, fysisk albumstruktur og ekte samleglede** i sentrum. Kamera og AI er friksjonsfjernere.
2. **Én felles database — tre adskilte brukernivåer:**
   - **Junior** (barn/unge): Helt uten priser (verifisert `0` NOK-beløp), uten kjøp/salg, uten reklame. Bruker vennlige tilstandsord (*Skinnende* / *Litt brukt* / *Godt brukt*), *Skattkiste*-metafor, *Oppdag & Lær* (Kongerekke, Tidsmaskin, Myntquiz, merker) og *Pokédex*-silhuetter — uten straffende daglige streaks.
   - **Samler** (viktig: **aldri bruk ordet «Amatør»**, det ble erstattet med «Samler»): Nordisk grunnskala (`0`, `0/01`, `01`, `1+`, `1`, `1-`, `2`), veiledende verdi-spenn, fysiske album/skrin og *Bytte, kjøp & salg*.
   - **Proff**: Full nordisk skala parallelt med Sheldon (`MS60–70`, `AU58`), tabellvisning med massebehandling, live smelteverdi-kalkulator (gull/sølv), forsikringsrapport (PDF) og hartberger-etiketter med QR.
3. **Startskjerm & ren hverdagsflate:**
   - Før man kommer inn i appen velger brukeren testrolle/nivå (**«Se som Junior»**, **«Se som Samler»** eller **«Se som Proff»**).
   - **Ingen nivåbryter inne i toppteksten i hverdags-UI** — nivåbytte og oppgradering ligger trygt under **Min side & Verktøy**.
4. **Hvorfor iPhone LiDAR ble droppet:**
   - Arve foreslo LiDAR for å unngå blitsrefleksjoner, men iPhone LiDAR har ca. 1 cm romlig oppløsning (laget for møbler/rom) og kan ikke lese årstall, relieff eller slitasje på en liten mynt.
   - **Valgt løsning:** Veiledning om diffust sidelys mot mørk/matt flate (blits av), 2-stegs forside/bakside-flyt (`1/2 Forside → 2/2 Bakside`), utskrivbar A4-fotomal med 32 mm kalibreringssirkler, samt multimodal AI.
5. **Ærlig AI og åpent dataeierskap:**
   - Skill strengt mellom **AI-forslag** (med gult usikkerhetsspenn og kandidatvelger) og **Din bekreftede grad**.
   - Ukjent verdi vises alltid som **«Ikke vurdert»** — aldri `0 kr`.
   - Brukeren eier alltid sine data: full CSV/JSON-eksport og -import, samt **30-dagers papirkurv**.
6. **Personvern og trygg handel:**
   - Fysisk lagringssted (album/lomme/skrin) og egen kjøpspris skal alltid ha **synlige låsikon** og aldri lekke ut i byttelister eller annonser.
   - Privat handel i *Bytte, kjøp & salg* merkes med **BankID-verifisert**-skjold.

---

## 3. Plattformens 5 hovedseksjoner & implementert funksjonalitet (v3)

Appen ligger i [`prototype.html`](../prototype.html) (bygget fra [`src/app.template.html`](../src/app.template.html) via [`scripts/build.py`](../scripts/build.py)) og dekker:

1. **Min myntsamling:** Visning som *Kort* (eller *Skattkiste* for Junior), *Tabell* (skjult i Junior), og *Mine album* (digital tvilling av fysiske permer/skrin med ledige lommer). Slankt mobildesign med 1 rad hurtigfiltre + halvhøyt bunnark (`#filter-sheet`) med levende treffantall.
2. **+ Registrer nye mynter:** Alle **6 fangstmetoder** gruppert etter situasjon (Hicks lov):
   - *Med kamera:* 1) **Foto + AI** (1 mynt, 2-steg forside/bakside, rand-notat), 2) **Batch-ark** (10–20 mynter på A4-mal). *(Batch skjules for Junior.)*
   - *Raskt uten kamera:* 3) **Hurtig avhuking** (Arves skål-metode across **14 norske myntserier 1874–2026** med nøkkelår ★), 4) **Stemme på norsk** (`nb-NO`).
   - *Stasjonært utstyr & import (Samler & Proff):* 5) **Kamerastasjon (USB/Web)** (`getUserMedia` + digital lupe), 6) **Excel / CSV-import**.
3. **Mynter jeg leter etter:** Kronologiske **Pokédex-silhuetter** per målserie (1-klikks avhuking når funnet, ingen streaks), spesifikk ønskeliste og delbar mangelliste.
4. **Bytte, kjøp & salg** *(erstattes automatisk av **Oppdag & Lær** i Junior)*: Kryss-sjekk mellom Arve, TG, Jøran og norske samlerlag med gjensidige byttetreff, trygg annonsekopiering, **BankID-verifisert**-skjold og synlig låsvarsel.
5. **Min side & Verktøy:** Nivåoppgradering, tema (**Auto / Lys / Mørk**), **Standard (16 px) / 55+ Lesemodus (18 px)**, forsikringsrapport (PDF), hartberger-etiketter med QR, komplett referansekatalog, live sølv/gull-smelteverdi (Proff), JSON/CSV-backup og 30-dagers papirkurv.

### Designmanualens visuelle grunnmur (v3 — WCAG 2.2 AAA)
- **Skandinavisk museumsro:** Varmt kalkpapir (`#F5F4F0` / `#FAF9F6`) i lys modus, dempet skifer (`#171A1F` / `#21252C`) i mørk modus, nordisk fjordblå (`#165370` / `#67BFE3`) for Samler/Proff og varm kobber/rav (`#964B00` / `#F0A854`) for Junior.
- **Myntpresentasjon:** Egen nøytral myntscene (`.coin-stage`), automatisk matt mørk proof-ring rundt blanke 0 / 0/01- og sølvmynter, proporsjonal millimeter-skalering (`Ø mm`), og interaktiv **1× / 2× / 4× lupe-zoom** med sidevending i myntkortet.
- **Typografi:** `Plus Jakarta Sans` til overskrifter, `Inter` (`tabular-nums`, `zero`, `cv05`) til UI/tabeller, `JetBrains Mono` til mynt-ID-er.

---

## 4. Viktige lenker, mapper og arbeidsflyt

- **Live nettside & mobilapp (GitHub Pages):** https://joledal-tech.github.io/myntgutta/prototype.html (direkte mobilvisning: https://joledal-tech.github.io/myntgutta/prototype.html?view=mobile)
- **GitHub-repo:** https://github.com/joledal-tech/myntgutta
- **Eksisterende sider som alltid må bevares:** [`index.html`](../index.html), [`verksted.html`](../verksted.html), samt `tg/index.html` på GitHub.
- **Google Drive-struktur (`Myntgutta`):**
  - Rotmappe: `1McJGVd2aDq-OqkGU3VOKO1K2rjhC2GKD`
  - `01_Møter_og_opptak/` — bl.a. `Møtenotater_031226.docx`
  - `02_Myntbilder_råfiler/T-G mynter/` — `IMG_1208.JPG`, `IMG_1209.JPG`
  - `03_Planer_og_maler/` — `Myntgutta_Produktverksted.html`
  - `04_Demo_og_eksport/` (`1BURcWFSw21iPnebMmR-0-zETOjGlwJAB`) — inkludert `Myntgutta_v1_Prototype.html` (`12eZgK1zE-32HsUyidIJIcVbbg5kWaKT8`)
- **Bygg & test lokalt:**
  1. Gjør endringer i [`src/app.template.html`](../src/app.template.html) (eller [`scripts/build.py`](../scripts/build.py)).
  2. Kjør `python3 scripts/build.py` for å oppdatere [`prototype.html`](../prototype.html).
  3. Verifiser i nettleser / automatisk test, commit og push til `main` på `joledal-tech/myntgutta`, og sjekk at live GitHub Pages-URL oppdaterer seg uten feil.

---

## 5. Dokumenter i `docs/`

- [`PROSJEKTHUKOMMELSE.md`](PROSJEKTHUKOMMELSE.md) — denne samlede prosjekthukommelsen.
- [`ux_ui_designmanual.md`](ux_ui_designmanual.md) — komplett UX/UI-designmanual (farger, typografi, nivåer, offline PWA, 7 fallgruver).
- [`moteanalyse_myntgutta.md`](moteanalyse_myntgutta.md) — full analyse av det 74 min lange oppstartsmøtet med Arve, Jøran og TG.
- [`teknisk_konseptforslag_myntgutta.md`](teknisk_konseptforslag_myntgutta.md) — teknisk arkitektur, datamodell (Norge → Global), faseplan og driftskostnader.
- [`myntanalyse_norske.md`](myntanalyse_norske.md) — 16/16 identifiserte norske mynter fra Arves testbrett (`IMG_9122` / `IMG_9123`).
- [`myntanalyse.md`](myntanalyse.md) — 18 blandede mynter fra testbilde `IMG_9115.jpeg`.
- [`markedsanalyse_facebook_grupper.md`](markedsanalyse_facebook_grupper.md) — vurdering av Facebook-grupper (offentlige vs. private, GDPR, verktøy og anbefalt semi-manuell AI-analyse etter spørsmål fra Arve).
- [`innledende_utforskning_marked_og_numista.md`](innledende_utforskning_marked_og_numista.md) — sammendrag fra innledende utforskning (markedsgap, Coiniverse-lærdom, Numista API/lisensbegrensning, prising og åpne beslutninger).
