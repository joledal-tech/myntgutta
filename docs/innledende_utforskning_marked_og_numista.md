# Myntgutta – Sammendrag fra innledende utforskning

## 1. Status og mål
Tidlig konseptfase for en ny app rettet mot **aktive myntsamlere**. Innhold, teknisk arkitektur og kommersielle rammer er ennå ikke besluttet.

---

## 2. Viktige markedsfunn
- **Tydelig markedsgap:** Mobilmarkedet domineres av AI-skannere (*CoinSnap, HeriBase, CoinIn*) som aktive samlere fraråder pga. svak varietetspresisjon, oppblåste prisestimater, manglende offline-støtte og aggressive ukeabonnementer. Samtidig mangler de seriøse plattformene moderne mobilapper (*Numista* avviste offisiell app i aug. 2026; *OpenNumismat* er desktop-fokusert).
- **Norsk/nordisk mulighetsrom:** Ingen dedikert mobilapp for norske mynter i dag. Internasjonale apper tvinger brukere inn i amerikansk Sheldon-skala (`1–70`) fremfor nordisk kvalitetsskala (`0` til `3`), og mangler norske varianter og katalogreferanser (*Norges Mynter*, Skaare, Brekke, Thesen, Sieg, `N#`).
- **Lærdom fra Coiniverse (konkurs juni 2025):** Ikke bygg forretningsmodellen rundt direktesalg av nye minnemynter eller ukontrollerte wiki-data – kvalitetssikrede katalogdata og annenhåndsmarkedet er avgjørende for tillit.

---

## 3. Numista og katalogdata (teknisk/juridisk nøkkelfunn)
- **Numista** er verdens største brukerbygde nettkatalog (560 000+ typer, svært god norsk dekning fra år 995) og bransjens sosiale knutepunkt for byttehandel.
- **Numista REST-API:** Gratis opptil 2 000 kall/mnd (uten bildesøk). Betalt plan fra 100 EUR i oppstart + min. 100 EUR/mnd (0,015 EUR/tekstsøk, 0,030 EUR/bildesøk, 0,010 EUR/salgsresultater).
- **Kritisk lisensbegrensning:** I en offentlig/kommersiell app kan man lagre `N#`-ID-er permanent, men **ikke** lagre/cache selve katalogdataene lokalt (kun utvalgt metadata i maks 7 dager). Full offline-katalog krever derfor et eget kuratert datasett (ev. Numista kun som valgfri synk/import).

---

## 4. Prising og forretningsmodell
- **Markedsreferanser:** Ærlige katalogapper ligger på ~200–300 kr/år (*Numista* ~20 EUR støtte, *CLZ* 19,99 EUR, papirkatalogen *Norges Mynter* 149–189 kr). AI-myntapper ligger på ~430–810 kr/år (*CoinSnap/HeriBase* 40–60 USD, *Maktun Pro+* 69,99 EUR).
- **Anbefalt modell:** Reklamefri freemium-kjerne med fri eksport (ingen ukeabonnement eller innlåsing) + årsabonnement på **249–399 kr/år** (39–59 kr/mnd) for bilde-ID, skylagring og pris-/porteføljeanalyse – dimensjonert mot løpende AI-/API-kost per bruker.

---

## 5. Produktideer og foreslått prioritering
- **v1 – Smalt, dypt og tillitvekkende (Norge/Norden):**
  1. **Assistert bilde-ID:** Foreslå topp 3–5 kandidater med konfidensgrad + manuell bekreftelse av år/variant (ikke «skråsikker» AI).
  2. **Lokal gradering og katalog:** Nordisk skala (`0`, `0/01`, `01`, `1+`, `1`, `1-`, `2`/`3`) med valgfri kobling til internasjonal/Sheldon og norske katalogreferanser.
  3. **Offline-first + åpent dataeierskap:** Full bruk på messer uten nett, samt enkel import/eksport (CSV/Excel/PDF) kompatibel med Excel, Numista og OpenNumismat.
  4. **Nøkterne priser:** Sanntids smelteverdi (NOK/EUR), egen kjøpshistorikk og etterrettelige kilder til realiserte salg fremfor ufiltrerte AI-gjetninger.
- **v2 – Sosialt lag:** Start lett med delbare ønske-/duplikatlister og ev. *crowd-grading*, før full byttemotor, rating og escrow.

---

## 6. Åpne beslutninger (neste steg)
1. **Ambisjon:** Prototype/MVP for validering, community-prosjekt eller kommersiell satsing?
2. **Scope i v1:** Kun Norge (f.eks. 1814–i dag), Norden/Europa eller globalt?
3. **Plattform:** Native mobilapp (React Native/Flutter) eller offline-first PWA?
4. **Datakilde:** Eget kuratert norsk datasett, Numista API eller hybrid?
5. **Kjernebruk i v1:** Samlingskatalog/offline-oversikt, bildeidentifisering eller verdi-/metallsporing først?

---

## 7. Lenker
- Markedsrapport (Gemini): [Kartlegging av apper for myntsamlere og mulighetsrommet for en ny løsning](https://share.gemini.google/XJsqlPC2xJEq)
- Numista katalog: https://en.numista.com/
- Numista API-oversikt: https://en.numista.com/api/index.php
- Numista API-priser og lisensvilkår: [Priser](https://en.numista.com/api/pricing.php) · [Lisensvilkår](https://en.numista.com/api/license.php)
