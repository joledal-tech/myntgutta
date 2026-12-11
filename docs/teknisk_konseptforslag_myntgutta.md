# Teknisk konseptforslag: Myntgutta-plattformen (Norge v1 → Global)

Dette dokumentet syr sammen **alle fire kildene** dere nå har på bordet — Arves 46-siders *Myntarkiv Global Edition 5.0*, det 74 minutter lange møteopptaket, TGs møtenotater og Jørans markedsanalyse — til et konkret **teknisk arkitektur-, database- og faseforslag** (Jørans oppfølgingsoppgave fra møtet).

---

## 1. Fem gullfunn fra Arves 46-siders PDF (som løfter planen)

Gjennomgangen av `Myntarkiv_5_Global_komplett.pdf` viser et langt mer gjennomtenkt og modent forarbeid enn det man rakk å gå i dybden på i møtet. Fem punkter peker seg ut som gull verdt fra dag én:

1. **Arves norske Excel-regneark er snarveien til Versjon 1 (s. 4, 6, 8, 34):** Arve har allerede et omfattende regneark over utgitte norske mynter. Etter kvalitetssikring og normalisering kan dette bli selve ryggraden i den norske referansekatalogen — uten å vente på eksterne katalogavtaler.
2. **Strengt skille mellom katalog og privat samling (s. 3–4, 23):** Én katalogpost kan ha mange fysiske mynter. Katalog-ID-er skal aldri endres (sammenslåinger får aliaser, slettinger arkiveres), slik at katalogoppdateringer **aldri** ødelegger brukernes samling, bilder eller albumplassering.
3. **Fullt dataeierskap og 30-dagers papirkurv (s. 21, 24):** PDF-en slår fast komplett eksport (Excel, CSV, PDF, JSON, ZIP med originalbilder) med støtte for re-import, pluss 30 dagers papirkurv — 100 % på linje med Jørans markedsanalyse om at samlere vil bort fra «innelåste» apper.
4. **Ærlig pris- og kvalitetsmodell (s. 18, 22):** AI-forslag lagres *separat* fra bekreftet kvalitet; riper/korrosjon/skader føres som egne felt; ukjent verdi vises som **ukjent** (ikke `0 kr`); og prisdata skal alltid ha kilde, dato, valuta og kvalitetsgrad.
5. **Kamerastasjon & trygg Junior-modus er ferdig tenkt (s. 5, 14–16, 36–38):**
   - **Junior** har tre alderstrinn (6–9 år m/høytlesing, 10–12 år m/tidslinje, 13–16 år m/økonomi & kilder), private profiler som standard, null reklame og null direktehandel/budgivning.
   - **Kamerastasjon** på PC/Mac via nettleserens `MediaDevices/getUserMedia` gir live digital lupe, delt skjerm og fotografering av forside/bakside/rand rett inn i databasen — uten ekstra programvare!

> [!TIP]
> **Rask seier allerede denne uken:** Be Arve laste opp det norske Excel-regnearket i `Myntgutta / 03_Planer_og_maler`, så kan vi automatisk validere, rydde og importere det rett inn i en første testdatabase!

---

## 2. Anbefalt teknisk arkitektur (Norge v1)

I PDF-en (s. 23) skisseres *Flutter/React Native + separat webapp*. For et lite gründerteam med moderne AI-utviklingsverktøy anbefaler vi en **smartere og mye raskere startarkitektur** som gir **én felles kodebase** for Mobil, iPad, PC/Mac og Storskjerm:

| Lag | Anbefalt teknologi | Hvorfor dette er riktig valg for Myntgutta |
|---|---|---|
| **Frontend (Mobil + iPad + PC/Mac)** | **Next.js (React + TypeScript) + PWA** *(pakkes med Capacitor til iOS/Android App Store i Fase 2)* | Én kodebase dekker både mobil, iPad-album, PC-tabeller, Storskjerm og Kamerastasjon (`getUserMedia`). Kan installeres rett på hjemskjermen og testes med 20–30 samlere på få uker — *før* AS og App Store-godkjenning. |
| **Offline-motor (Myntmesser)** | **IndexedDB (Dexie.js / PowerSync)** lokalt i enheten | Hele den norske katalogen (~1 500–2 500 typer) + brukerens samling ligger bufret lokalt. Lynraskt søk uten dekning på messer; nye registreringer og AI-jobber legges i kø og synkes automatisk når nettet er tilbake. |
| **Database & Autentisering** | **Supabase (PostgreSQL + Auth + Row Level Security)** | Relasjonsdatabase i verdensklasse (perfekt for katalog ↔ samling ↔ album ↔ prishistorikk). Row Level Security sikrer at private samlinger og Junior-profiler er 100 % isolert per konto. |
| **Bildelagring (Original + utsnitt)** | **Cloudflare R2** (S3-kompatibel) | **0 kr i utgående båndbredde (egress)** — enormt viktig når brukere laster inn tusenvis av høyoppløselige myntbilder og blar i digitale album. Lagrer original, komprimert visningskopi og rettvendt sirkelutsnitt. |
| **AI-motor (Foto, Batch & Stemme)** | **Gemini multimodal API** *(bak eget API-lag så modeller kan byttes)* | Bevist **16/16 treff** på Arves norske mynter i vår egen test. Håndterer både enkeltmynt, batch-ark (10–20 mynter + automatisk rotasjon/utklipp) og håndfri stemmeregistrering på norsk dialekt. |
| **Hosting & Distribusjon** | **Vercel** (eller Cloudflare Pages) + **GitHub** | Automatisk publisering fra kode, gratis/billig i pilot, SSL og globalt CDN inkludert. |

### Estimert driftskostnad i pilot og tidlig fase
En stor fordel med denne stacken er ekstremt lav terskelkostnad mens dere validerer markedet:

| Fase | Brukere | Estimert skydrift + AI/mnd | Kommentar |
|---|---|---|---|
| **Pilot (Dag 1–60)** | 3–30 samlere | **~0 – 300 kr/mnd** | Gratisnivå på Supabase, Vercel og R2 dekker nesten alt; kun små API-kostnader til AI-skann. |
| **Tidlig lansering Norge** | 500–1 000 aktive | **~600 – 1 500 kr/mnd** | Supabase Pro (~270 kr), R2-lagring (~50–150 kr), Gemini AI (~300–900 kr avhengig av bildevolum). |
| **Skalering Norden** | 5 000+ aktive | **Skalerer med inntekt** | Betales komfortabelt av 5–10 % konvertering på Pluss-abonnement (f.eks. 49–79 kr/mnd eller 349 kr/år). |

---

## 3. Felles datamodell (Klar for Norge → Verden)

Datamodellen bygger fra dag én på Arves viktigste arkitekturkrav: **global katalogstruktur** + **private samlinger med unik mynt-ID** + **digital tvilling av fysiske album** + **aldersmodus og historikkfelter**.

```mermaid
erDiagram
    COUNTRY_PACK ||--o{ CATALOG_COIN : "inneholder"
    CATALOG_COIN ||--o{ CATALOG_ALIAS : "bevarer historisk ID"
    CATALOG_COIN ||--o{ PRICE_RECORD : "har prisdata (kilde/dato/grad)"
    CATALOG_COIN ||--o| HISTORY_CARD : "har Junior-historiekort"

    USER_ACCOUNT ||--o{ PROFILE : "har voksen- og juniorprofiler"
    PROFILE ||--o{ ALBUM : "eier fysiske album"
    ALBUM ||--o{ ALBUM_SLOT : "har sider, rader og lommer"
    PROFILE ||--o{ COLLECTION_ITEM : "eier unike fysiske mynter"
    CATALOG_COIN ||--o{ COLLECTION_ITEM : "refererer til"
    ALBUM_SLOT |o--o| COLLECTION_ITEM : "plassert i"
    COLLECTION_ITEM ||--o{ COIN_IMAGE : "har forside/bakside/rand"
    PROFILE ||--o{ SHARE_LINK : "deler mangler/dubletter/album"
```

### Nøkkelfelter som sikrer kvalitet fra første linje kode
- **`CATALOG_COIN` (Global referanse):** `id` (stabil UUID + lesbar kode som `NO-1KR-1967`), `country_code`, `issuer`, `currency`, `denomination`, `year`, `year_range`, `variant`, `regent`, `metal`, `fineness` (for automatisk **smelteverdi**), `weight_g`, `diameter_mm`, `mintage`, `catalog_refs` (`NM#`, `Sieg`, `KM#`, `Numista`), `pack_version`.
- **`COLLECTION_ITEM` (Hver fysiske mynt):** `id` (unik mynt-ID for etikett/QR), `profile_id`, `catalog_coin_id`, `status` (`hovedsamling` | `dublett` | `til_salgs` | `til_bytte` | `solgt`), `confirmed_grade`, `grade_system` (`nordic` | `sheldon`), `ai_suggested_grade`, `damage_flags` (`riper`, `korrosjon`, `renset`, `kantstøt`), `purchase_price`, `purchase_date`, `provenance`, `slot_id`, `deleted_at` (30-dagers papirkurv).
- **`ALBUM` & `ALBUM_SLOT`:** `name`, `cover_color_or_image`, `storage_type` (`album` | `skrin` | `kapsel` | `eske`), `pages`, `rows`, `cols`, og støtte for både faste forhåndsdefinerte årstallslommer og frie lommer.

---

## 4. Fire likestilte måter å registrere mynter på (AI er aldri tvang)

Ved å skille **registreringsmotoren** fra selve databasen kan brukeren velge den metoden som passer situasjonen best:

1. **Hurtig avhuking per valør *(Arves favoritt for bokser & skåler)*:** Velg f.eks. *10 øre · Olav V* → trykk én gang på hvert årstall du har i skåla → automatisk lagt inn med unik ID (dobbeltrykk = dublett).
2. **Batch-AI på fotomal *(Jørans favoritt — allerede bevist 16/16!)*:** Legg 10–16 mynter på en matt/printbar fotomal i vanlig sidelys (kameraet slår automatisk av blitz og Live Photo). AI finner diameter, klipper ut rettvendte sirkelbilder, parer forside/bakside og godkjenner trygge treff (`>95 %`), mens kun slitte/usikre mynter flagges til 3-sekunders kontroll.
3. **Håndfri stemmeregistrering *(ny AI-mulighet)*:** Si *«10-øre 1954 kvalitet 01, og 1957 to stykker i album 3 side 4»* mens du holder lupe og pinsett.
4. **Kamerastasjon på PC/Mac *(Arves USB-lupe-visjon)*:** Nettleseren kobles rett til USB-makrokamera eller mobil via `getUserMedia` — live digital lupe på venstre halvdel, registreringskort + «Neste ledige lomme» på høyre.

---

## 5. Anbefalt faseplan (Estimat per fase med tydelige beslutningsporter)

I tråd med Arves prinsipp på s. 33 (*«Be om et estimat per fase, ikke én stor totalbestilling»*) og 90-dagers pilotplanen på s. 31:

| Fase | Innhold & leveranse | Beslutningsport før neste steg |
|---|---|---|
| **Fase 0: Datagrunnlag & låst scope** *(1–2 uker)* | Importere og vaske Arves norske Excel-regneark. Sammenligne svarene til Arve, TG og Jøran fra Produktverkstedet. Velge navn og sjekke domene/varemerke. | Enighet om navn, v1-moduler og vasket norsk katalogdatasett. |
| **Fase 1: Norge v1 – Kjernen (PWA)** *(4–6 uker)* | Norsk referansekatalog, hurtig avhuking, batch-AI + enkeltmyntfoto (m/automatisk rettvendt utsnitt), fysisk albumkart, mangler/dubletter, offline-støtte, fri eksport (CSV/Excel/JSON) og 1-klikks forsikrings-PDF. | **Pilot med 20–30 samlere (Dag 1–30):** Mål ≥70 % registrerer ≥5 mynter, ≥90 % AI-treff på testsett, raskere enn Excel/papir. |
| **Fase 2: Glede, Nivåer & App Store** *(6–8 uker)* | Stift **AS** + Apple/Google utviklerkontoer. Pakk til iOS/Android App Store. Aktiver **Junior-modus** (historiekort, kongerekke, «hva kostet det?», quiz), **Proff-gradering + live smelteverdi**, delbare lenker, PC Kamerastasjon og Pluss-abonnement. | **Betatest (Dag 31–60):** ≥30 % aktive etter 4 uker + dokumentert betalingsvilje på Pluss. |
| **Fase 3: Fellesskap, Utstyr & Norden** *(løpende)* | Automatisk dublett↔mangel byttematching, etikettprinter-maler, affiliate/partneravtaler (f.eks. Oslo Myntgalleri, Numisma, Samler-Børsen) og første nye landpakke (Sverige/Danmark). | Positivt dekningsbidrag på Pluss + partnerprovisjon. |
| **Fase 4: Markedsplass & Auksjon** *(kun etter bevist base)* | Fastpris-salg direkte fra myntkortet med verifiserte selgere og betalingsleverandør (Stripe Connect/Vipps). Egen auksjonsmotor og eventuell egen nettbutikk først etter juridisk/MVA-/angrerett-avklaring. | Tilstrekkelig aktivt handelsvolum og avklart juss/skatt. |

---

## 6. Viktige avklaringer som fortsatt står åpne (til møtet etter spørreskjemaet)

1. **Arves Excel-regneark:** Hvilke kolonner og årganger dekker det i dag, og hvilke kilder bygger det på (så vi sikrer 100 % ren opphavsrett)?
2. **Referansebilder i katalogen:** Starter vi med åpne kilder (Wikimedia/museer) + egne standardiserte opptak fra Arve og TGs samlinger, eller tar vi tidlig partnerprat med et norsk mynthus?
3. **Navn & domene:** Norsk + internasjonalt navn (f.eks. fra navneverkstedet i skjemaet) før domene og varemerke sikres.
4. **AS og eierstruktur:** Avklare når AS-et stiftes (før eller etter lukket pilot med 20–30 samlere) og rollefordeling mellom Arve, TG og Jøran.
