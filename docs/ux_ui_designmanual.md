# UX/UI-designmanual for Myntgutta (Gemini Deep Research)

Kilde: Deep Research-rapport levert av Jøran (11. desember 2026). Brukes som designsystem-grunnmur for Myntgutta Web & Mobil (PWA).

## 1. Topp 10 designprinsipper
1. **Mynten er alltid helten, aldri krommet rundt** — mobilflaten åpner rett i myntene (kollapset toppflate <= 56 px, filtre i bunnark).
2. **Aldri gjett selvsikkert når AI er usikker** — skill «AI-forslag» (med spenn og kandidatvelger) fra «Din bekreftede grad»; ukjent verdi = «Ikke vurdert» (aldri `0 kr`).
3. **Skandinavisk museumsro fremfor ekstreme bakgrunner** — varmt kalkpapir (`#F5F4F0`) i lys modus, dempet skifer/grafitt (`#171A1F`) i mørk modus, og dedikert `bg.coinStage` (`#E4E2DC` / `#2A2F38`) + `bg.coinProofRing` (`#2B3038`) for blankt sølv/proof.
4. **Progressiv avsløring uten nivåstøy** — Junior, Samler og Proff deler én database, uten nivåknapper i hverdags-UI; oppgradering skjer på *Min side*.
5. **Nysgjerrighet slår tvangsmessige streaks** — Pokédex-silhuetter, Kongerekke og Tidsmaskin i Junior uten straffende streaks eller priser.
6. **Tall og katalogkoder skal skannes feilfritt** — `tabular-nums`, `zero`, `cv05` på Inter + JetBrains Mono for ID-er (`NO-0014`).
7. **Én-hånds ergonomi og lesbarhet for 55+** — min 16 px brødtekst (18 px lesemodus), min 14 px metadata, trykkflater >= 44×44 px.
8. **Offline-først på myntmesser og i kjellere** — lokal IndexedDB + vedvarende `syncQueue` med iOS Safari-fallback.
9. **Privat eierskap forblir privat** — synlig låsikon på fysisk album/lagringssted og kjøpspris; BankID-verifisering ved privat bytte/salg.
10. **Først verdi, så friksjon** — identifiser første mynt og opplev historien før detaljert katalogisering eller betaling.

## 2. Fargepalett (WCAG 2.2 AA/AAA-verifisert)
| Token | Lys modus | Mørk modus | Bruk |
| :--- | :---: | :---: | :--- |
| `bg.canvas` | `#F5F4F0` | `#171A1F` | Hovedbakgrunn (varmt kalkpapir / skifer) |
| `bg.surface` | `#FAF9F6` | `#21252C` | Myntkort, tabellrader, paneler |
| `bg.elevated` | `#FFFFFF` | `#2A2F38` | Modaler, bunnark, hurtigmenyer |
| `bg.coinStage` | `#E4E2DC` | `#2A2F38` | Nøytral visningsflate bak utklippet mynt |
| `bg.coinProofRing` | `#2B3038` | `#171A1F` | Matt mørk ring rundt blankt sølv/proof |
| `text.primary` | `#181B20` | `#F0EFEA` | Overskrifter, brødtekst, hovedtall (15:1+) |
| `text.secondary` | `#505662` | `#A8B0BE` | Metadata, katalogfelt (7:1+ AAA) |
| `border.strong` | `#7B808A` | `#737D8F` | Felt, aktive rammer, skillelinjer |
| `accent.primary` | `#165370` | `#67BFE3` | Nordisk fjordblå (Samler & Proff) |
| `accent.onPrimary` | `#FFFFFF` | `#10171D` | Tekst/ikon på fylt primærknapp |
| `accent.junior` | `#964B00` | `#F0A854` | Varm kobber/rav (Junior-modus) |
| `accent.onJunior` | `#FFFFFF` | `#10171D` | Tekst/ikon på fylt Junior-knapp |
| `status.success` | `#19613E` / `#E6F2EC` | `#6DD19C` / `#182E24` | Bekreftet grad, mål nådd, trygg handel |
| `status.warning` | `#854C00` / `#FDF2E0` | `#F5B85C` / `#302517` | Lav AI-sikkerhet, mangler bakside |
| `status.danger` | `#A8241D` / `#FCEAE9` | `#F28B82` / `#331D1E` | 30-dagers papirkurv, varsel |
| `status.info` | `#1A527A` / `#E6F0F8` | `#7CC4F2` / `#1A2936` | Bytte-radar, synk-kø |

## 3. Typografi & Geometri
- **Overskrifter (`font.display`):** `Plus Jakarta Sans` (600, 700, 800)
- **UI & brødtekst (`font.ui`):** `Inter` (400, 500, 600 — self-hosted med `tnum`, `zero`, `cv05`)
- **Mynt-ID & QR (`font.mono`):** `JetBrains Mono` (500)
- **Størrelser:** Brødtekst 16 px (18 px i 55+ lesemodus), metadata gulv 14 px, trykkflater >= 44×44 px, avrunding 8/12/16/9999 px.

## 4. Nivådifferensiering & Seksjonsgrep
- **Junior:** Kobber/rav-aksent (`#964B00` / `#F0A854`), rundere kort (16 px), enkle tilstandsord («Skinnende», «Litt brukt», «Godt brukt»), kun 3 registreringsmetoder (Foto+AI, Hurtig avhuking, Stemme), Pokédex-silhuetter, Kongerekke, Tidsmaskin og Myntquiz. Null priser, null handel, null streaks.
- **Samler:** Nordisk fjordblå (`#165370` / `#67BFE3`), nordisk kvalitetsskala (0–2), veiledende spenn, albumtvilling med klype-zoom/liste-veksler, BankID-merket bytte-radar med synlig låsikon på privat album/kjøpspris.
- **Proff:** Strammere arbeidsrader, nordisk + Sheldon parallelt, live sølv-/gull-smelteverdi, 4× lupe-zoom, forsikringsrapport PDF, hartberger-etiketter med QR og full CSV/JSON-eksport.
- **+ Registrer (Hicks lov):** Gruppert i 3 situasjonsgrupper: (1) *Med kamera (Anbefalt)*: Foto+AI + Batch-ark, (2) *Raskt uten kamera*: Hurtig avhuking + Stemme, (3) *Stasjonært utstyr & import* (kun Samler/Proff): USB-kamerastasjon + Excel/CSV.
