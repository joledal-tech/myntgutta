# Møteanalyse: Myntarkiv-appen («Myntgutta»)

Gjennomgang av hele møteopptaket (`Myntarkivapp inn i evigheten`, 2. desember 2026, 74 min 24 sek) — inkludert lydspor og skjermdelinger fra alle tre deltakerne.

> [!NOTE]
> Denne oppsummeringen bygger utelukkende på selve videoopptaket. Følgedokumentene i Drive (`Møtenotater_031226.docx` og `Myntarkiv_5_Global_komplett.pdf`) kan kobles på i neste steg for å sy alt sammen til en komplett produktspesifikasjon.

---

## 1. Hvem som er med og dynamikken i møtet

| Deltaker | Perspektiv & rolle i samtalen | Viktigste bidrag i møtet |
|---|---|---|
| **Arve Kvalvik** | Domenekspert, samler og idémaker (*Myntarkiv 5.0*) | Kjenner samlerens faktiske hverdag og friksjon; brenner for enkelhet, fysisk albumstruktur, etiketter, utstyrsøkosystem og rekruttering av juniorer. Kan håndtere selskapsstiftelse (AS). |
| **Jøran Ledal** | Teknologi-, AI- og produktarkitektur | La frem fersk markedsanalyse (Gemini Deep Research), argumenterte for én felles database med flere UI-nivåer, hybrid web + mobil, batch-AI på flere mynter samtidig, og beviste rask bygging ved å vise sin egen AI-utviklede treningsapp. |
| **Thor-Gustav (TG) Allum** | Sparringspartner, test og koordinering | Delte Arves konseptdokument, pekte på verdibehovet hos samlere og tilgjengelige API-/graderingsløsninger, og kjørte en live sammenligningstest i Copilot med iPhone-bilder av en dansk 20-krone gullmynt fra 1911. |

**Felles konklusjon i møtet:** Alle tre har sterk tro på både behovet, timingen (frimerkesamling dør ut, mens myntsamling vokser kraftig i Norge) og det kommersielle potensialet. Det ble understreket at man bør **holde kortene tett til brystet** («gå stille i dørene») til kjernekonseptet og navnet sitter, samtidig som man holder god progresjon.

---

## 2. Hva slags app dere ønsker å utvikle

### Kjerneposisjonering: Database og oversikt først — ikke bare «skann og gjett»
Det viktigste strategiske skillet som kom frem i møtet (særlig tydeliggjort av Arve og bekreftet av Jørans markedsanalyse):

- **Dagens apper** (f.eks. *CoinSnap*, *CoinIn*, *CoinScope*) er bygget rundt kameraet som hovedprodukt («skann én mynt → få et overdrevet prisanslag → bli fanget i dyrt ukeabonnement»). Seriøse plattformer (*Numista*, *uCoin*, *OpenNumismat*) mangler moderne, dedikerte mobilapper og støtter ikke nordisk gradering eller reelle norske priser.
- **Deres app** skal ha **den strukturerte samlingsdatabasen og oversikten** som kjerne. Kamera og AI er *hjelpemidler for å fjerne friksjon*, ikke en tvangstrøye.
- **Hovedprinsipp:** Ekstrem **enkelhet** («Apple-enkelt, ikke tungvint og nerdete»). Det skal være lav terskel for å komme i gang med en boks full av mynter — men dypt nok til å vokse med samleren.

### Arkitekturprinsipp: Én felles database — tre brukeropplevelser
Dere landet på en svært ren produktidé: **én felles underliggende katalog- og samlingsdatabase**, eksponert gjennom **tre tilpassede grensesnittnivåer** på både **mobil og web/desktop**:

```mermaid
flowchart TD
    DB["Felles kjerne: Referansekatalog (Norge -> Norden -> Verden) + Unik Mynt-ID + Fysisk Albumkart"]

    subgraph IN["Valgfrie registreringsmetoder"]
        IN1["1. Hurtig avhuking per valør (sortert i skåler)"]
        IN2["2. Batch-foto med AI (10-16+ mynter på ett ark)"]
        IN3["3. Enkeltmynt / kamerastasjon (LED-stativ / USB-lupe)"]
    end

    subgraph UI["Tre nivåer på Mobil + Web/PC/iPad"]
        U1["Junior: Historie, lek, delbart digitalt album"]
        U2["Amatør (brødvaren): Enkel oversikt, mangler, dubletter"]
        U3["Proff: Detaljgradering, riller, glans, renset-status, portefølje"]
    end

    subgraph OUT["Verdi & Økosystem"]
        O1["Fysisk oversikt: Album, side, lomme + Etikettprinter"]
        O2["Bytte/salg: Mangelliste, dublettmatch, sosial deling"]
        O3["Rapporter: Forsikringsrapport, åpen eksport, offline på messe"]
        O4["Inntekt: Landpakker, moderat abonnement, utstyr/partnere"]
    end

    IN --> DB
    DB --> UI
    UI --> OUT
```

### De tre målgruppene
1. **Junior / Ungdom:** Gamification («mangler bare én for komplett serie!»), historisk kontekst (*hvilken konge regjerte? hva kunne du kjøpe for 1 krone i 1873?*), delbart **digitalt myntalbum** på mobil som venner kan bla i, og enkel sammenligning/bytte (bl.a. idé om NFC/deling mellom mobiler).
2. **Amatør / Hobbysamler («brødvaren» — massemarkedet):** Har mynter i bokser, glass og 4–5 vanlige fysiske albumtyper (verdi typisk 5–300 kr). Trenger rask registrering, null mas og umiddelbar oversikt over hva man har, hvor det ligger, hva man mangler og hvilke dubletter man kan selge/bytte.
3. **Proff / Avansert samler:** Mynter i 10 000+ kr-klassen. Trenger avanserte felt (nordisk skala `0` til `1-` samt Sheldon/europeisk, kanter/riller, millimeter-slitasje, preg/glans, renset/pusset-markering), realiserte auksjonspriser, kryssreferanser (*Norges Mynter* NM#, Sieg, KM#, Numista N#) og full porteføljekontroll på storskjerm.

---

## 3. Nøkkelfunksjoner som ble diskutert

| Område | Ønsket funksjonalitet fra møtet |
|---|---|
| **Referansekatalog & ekspansjon** | Forhåndsutfylt offisiell myntkatalog med faste fakta (valør, årstall, metall, vekt, diameter, opplag). **Pilotmarked: Norge**, men datamodellen bygges fra dag én med landskoder, regenter og historikk for utvidelse til **Norden → Europa → Verden** (landpakker). |
| **Registrering uten friksjon** | **Flere metoder side om side:** (1) Manuell hurtig-avhuking per valør (sorter alle 10-ører og huk av årstall), (2) visuell dra-og-slipp, (3) batch-foto av mange mynter samtidig som AI segmenterer og identifiserer for rask bekreftelse, (4) skrivebords-kamerastasjon (mobil i LED-stativ eller USB-lupe i hjørnet av skjermen). Også idé om **fotomaler/ark med sirkler** (fysiske ark eller printbar PDF). |
| **Unik ID & fysisk lagerkart** | Hver fysiske mynt får sin egen **unike database-ID**. Brukeren registrerer sine fysiske album (ferdige maler for vanlige albumtyper eller egendefinert: bilde av perm, antall sider, lommer per side), slik at appen alltid viser nøyaktig hvor mynten ligger (f.eks. *Album #6, side 12*). |
| **Etikettprinter** | Integrasjon mot liten etikettprinter for å skrive ut klistrelapper til myntrammer/hartbergere (valør, årstall, unik ID) — slutt på uleselig håndskrift med penn. |
| **Assistert AI-ID (ikke overmodig gjetting)** | I stedet for skråsikre feilgjettinger viser AI topp 3–5 kandidater med konfidensgrad og tydelige kjennetegn. Kan også kjøres i to steg (forside + bakside). |
| **Gradering & verdi** | Støtte for **nordisk kvalitetsskala (`0`, `0/01`, `01`, `1+`, `1`, `1-`)** + europeisk/Sheldon. Prisestimater basert på **realiserte auksjonspriser** (ikke oppblåste eBay-utropspriser) kombinert med **sanntids smelteverdi** (sølv/gull) i NOK/EUR. Verdi skal ikke overskygge samleoversikten, men være tilgjengelig når man finner noe sjeldent. |
| **Oversikt, bytte & eksport** | Automatisk liste over **mangler** og **dubletter**, én-klikks eksport/forespørsel til handel eller bytte, **forsikringsrapport** (dokumentasjon av hele samlingen og verdi med ett klikk), samt sosial byttematching (dublett mot andres ønskeliste). |
| **Offline-modus** | Full tilgang til egen samling og katalog uten mobildekning — avgjørende på **myntmesser** og loppemarkeder. |
| **Økosystem & tilbehør** | Tilkoblet utstyrsbutikk / partneravtaler med provisjon på album, hartbergere, luper, lysstativer og fotomaler. Markedsføringskanal via norske myntpodkaster/YouTube (f.eks. miljøet med ~4 000 følgere Arve følger) og eventuelle influensere. |

---

## 4. Markedsrommet (fra Jørans analyse i møtet)

Jørans markedsanalyse (*Numismatikk Analyse 2026*, vist på skjerm ved 19:00, 42:00 og 52:00) gir et veldig tydelig bilde av hvorfor ideen treffer et reelt hull:

- **0 norske mobilapper** støtter i dag nordisk gradering (`0–3`) kombinert med reelle norske markedspriser.
- **Stort volum, feil produkt:** *CoinSnap* har **10M+ nedlastinger**, men mangler sosial samhandling og offline-modus. *Numista* har **560 000+ typer** (280 000+ mynter), men har avvist å lage en offisiell mobilapp.
- **Fire dokumenterte smertepunkter i dagens apper som dere kan vinne på:**
  1. **Oppblåste AI-prisestimater** (blander slitte bruksmynter med eBay-utropspriser og toppgraderte MS67-mynter).
  2. **Aggressive abonnementsfeller** (ukentlige trekk på 10,99–39 USD/uke etter «gratis» skann).
  3. **Manglende offline-modus** på myntmesser.
  4. **Innelåste samlingsdata** (eksport til CSV/Excel låst bak betalingsmur eller fraværende).

---

## 5. Viktige avveininger og risikopunkter å avklare i planleggingen

Underveis i samtalen dukket det opp noen spennende faglige spenninger og fallgruver som er gull verdt å ta stilling til tidlig:

> [!IMPORTANT]
> **1. Scope-kontroll (MVP vs. 46-siders global visjon)**
> Arves *Myntarkiv 5.0* rommer et komplett globalt økosystem (markedsplass, auksjoner, fysisk utstyrsbutikk, kamerastasjon, Junior-modus, etikettprinter, landpakker). For å sikre progresjon og validere betalingsviljen bør dere skille knallhardt mellom **versjon 1 (Norge MVP)** og senere faser — men designe datamodellen slik at utvidelsene glir rett inn.

1. **Batch-AI vs. manuell avhuking (allerede delvis besvart i praksis!):**
   - Arve var skeptisk til at batch-foto av mange mynter fungerer godt nok på slitte/mørke mynter og blitz-refleksjoner, og mente avhuking er 10× raskere. Jøran mente moderne multimodal AI løser det langt bedre enn tidligere.
   - **Status etter testen av bildene Arve sendte i slutten av møtet:** Vi fikk 15/18 treff på den rotete utenlandske blandingen (`IMG_9115.jpeg`) og **16/16 treff** på de 16 norske myntene (`IMG_9122` / `IMG_9123`) — inkludert automatisk rettvendte utsnitt til en interaktiv katalog! Samtidig har Arve et godt poeng på sterkt slitte jern-/sinkmynter og blitzlys. **Konklusjon:** Støtt *både* hurtig-avhuking og batch-AI (gjerne med enkel fotomal/diffust lys).
2. **Teknisk realitetssjekk rundt iPhone LiDAR:**
   - Arve foreslo å bruke iPhone LiDAR-skanner for å lese myntene uten lys- og blitzproblemer. Tanken er smart, men iPhones LiDAR-sensor har ca. 1 cm romlig oppløsning (laget for rom/møbler/store objekter) og kan ikke fange fine detaljer som årstall og relieff på en 10-øre.
   - **Bedre løsning:** God veiledning i kamera-UI (ingen blitz/diffust sidelys, automatisk fokus/makro), utskrivbar fotomal med mørk/matt bakgrunn for riktig målestokk (diameter-måling!) og AI-normalisering av lys.
3. **Forretningsmodell: Åpenhet vs. innelåsing:**
   - I møtet ble både *«åpent dataeierskap og ærlig prising»* (fra markedsanalysen) og *«online database som gjør at man nesten kidnapper kunden»* nevnt.
   - **Anbefaling:** Gå for **åpent dataeierskap (fri eksport) + gratis kjerne med tydelige grenser + moderat årsabonnement / engangskjøp for landpakker og proffverktøy** (f.eks. forsikringsrapport, ubegrenset AI-skann, avanserte auksjonsdata, bytte-motor). Samlere snakker sammen i lukkede miljøer — tillit gir gratis vekst, mens innelåsing gir slakt.
4. **Patent på app-idé vs. reelle konkurransefortrinn:**
   - Arve nevnte patent (ca. 8 000 kr) for å beskytte ideen. I Norge og Europa kan rene programvare- og forretningsidéer normalt **ikke** patenteres (med mindre det finnes en helt ny teknisk oppfinnelse).
   - **Bedre beskyttelse:** Registrer **varemerke og domene** når navnet er valgt (rimelig og effektivt), og bygg reelt forsprang gjennom **fart, nordisk datakvalitet, enkelhet og tidlig allianse med det norske samlermiljøet**.
5. **Opphavsrett til katalogdata og referansebilder:**
   - Som Arve riktig påpekte, er faktadata om offentlige mynter (årstall, valør, metall, vekt, diameter, opplag) fritt tilgjengelige fakta.
   - Derimot er **fotografier, beskrivelser og pristabeller** fra eksisterende kataloger (f.eks. *Norges Mynter*) beskyttet av opphavsrett — å skrape og AI-redigere andres bilder gir juridisk risiko ved kommersiell lansering.
   - **Ryddig løsning fra dag 1:** Bygg egen referansebase via åpne kilder (Wikimedia Commons / offentlige museumssamlinger med fri lisens), egne standardiserte opptak (dere har jo tusenvis av mynter selv!), brukerbidrag med lisenssamtykke, eller et tidlig **partnerskap med en norsk aktør/katalogutgiver**.
6. **Selskapsform og rekkefølge:**
   - Dere ble enige om et **AS** (10 000 kr per person) for App Store-/Google Play-publisering og drift — **etter** at kjernekonsept, struktur og navn er på plass. Det er en veldig fornuftig rekkefølge.

---

## 6. Forslag til realistisk faseplan

| Fase | Fokus | Leveranse |
|---|---|---|
| **Fase 0: Konsept & Avklaring** *(nå)* | Samle trådene fra videoen, `Møtenotater_031226.docx` og `Myntarkiv_5_Global_komplett.pdf`. | Låst produktspesifikasjon for MVP, valg av navn/domene, avklart datakilde for norsk referansekatalog og prismodell. |
| **Fase 1: MVP Norge (Web + Mobil-vennlig)** | Kjerneopplevelsen for **Amatør** — bygget på skalerbar datamodell. | Norsk referansekatalog (1874–i dag), hurtig-avhuking per valør + batch-AI-skanning (som allerede er bevist!), enkel album-/plasseringsoversikt, mangel- og dublettliste, offline-tilgang og eksport/forsikringsrapport. |
| **Fase 2: Engasjement, Proff & Sosialt** | Utvide brukergruppene og bygge nettverkseffekt. | **Junior-modus** (historie, kongerekke, delbart digitalt album), **Proff-modus** (nordisk `0–1-`, detaljerte felt, realiserte auksjonspriser + smelteverdi), byttematching, etikettprinter og dedikert mobilapp (iOS/Android) under AS-et. |
| **Fase 3: Økosystem & Ekspansjon** | Skalerbare inntektsstrømmer. | Landpakker (Norden → Europa → Verden), kamerastasjon/USB-lupe, partnerbutikk for samlerutstyr og samarbeid med podkaster/mynthandlere. |

---

## 7. Anbefalte neste steg

1. **Koble på de to skriftlige dokumentene:** Skal jeg lese gjennom `Møtenotater_031226.docx` (fra TG i `01_Møter_og_opptak`) og Arves 46-siders `Myntarkiv_5_Global_komplett.pdf` nå, slik at vi får én samlet oversikt over hva som er likt, hva som mangler i møtet, og hvordan vi skjærer ut en skarp MVP?
2. **Avklare nøkkelvalg sammen:** Når vi har hele bildet, kan vi spisse de 5–6 viktigste produktbeslutningene (MVP-omfang, katalogkilde, prismodell, navn, plattformvalg). *(Tips: Du kan gjerne bruke `/grill-me` hvis du vil gå gjennom designvalgene systematisk i en kort intervjurunde, eller `/plan` når vi skal lage selve utviklingsplanen.)*
3. **Sammenligningstest (valgfritt):** TG nevnte også i møtet at det hadde vært gøy å sammenligne Copilot og Gemini på den danske 1911-gullmynten hans — hvis dere vil teste det, kan vi kjøre den også.
