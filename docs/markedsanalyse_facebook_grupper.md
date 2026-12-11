# Markedsanalyse av Facebook-grupper (Myntgutta)

**Dato:** 11. desember 2026  
**Bakgrunn:** Spørsmål fra Arve om bruk av AI/web-scrapere for å hente data fra Facebook-grupper (kjøp, salg, bytte, samlere) for å kartlegge hva som selges/kjøpes, tilstand, priser og potensielle kunder – kontra manuelt arbeid.

---

## Viktige funn

* **Tekniske begrensninger (Facebook/Meta):**
  * **Offentlige grupper:** Kan skrapes relativt enkelt med ferdige verktøy uten å koble på egen konto.
  * **Private/lukkede grupper** (som de fleste samler- og kjøp/salg-grupper er): Krever innlogget økt via egen Facebook-konto. Dette bryter Metas brukervilkår og gir reell risiko for å få kontoen midlertidig sperret eller utestengt.
* **GDPR og personvern:**
  * Automatisk innsamling og lagring av personlister («hvem» som kjøper/selger hva) uten samtykke er problematisk etter GDPR.
  * Anonymisert markedsanalyse (hvilke objekter som går, etterspørsel, prisnivå og tilstand) er uproblematisk og gir høyest praktisk verdi.

## Verktøy og lenker

* **[Apify](https://apify.com/)** (*Facebook Groups Scraper*): Mest modent verktøy for stikkprøver i *offentlige* grupper uten bruk av egen konto.
* **[Phantombuster](https://phantombuster.com/) / nettleserutvidelser:** Kan lese lukkede grupper via egen innlogging, men frarådes på grunn av høy konto-risiko.

## Anbefalt løsning & ideer

* **Semi-manuelt uttrekk + AI-analyse (anbefalt):**
  1. Gjør målrettede manuelle søk i de viktigste gruppene (f.eks. på «ønskes kjøpt», nylige salg og spesifikke mynttyper/årganger).
  2. Mat et anonymisert utvalg av innleggene inn i AI for å oppsummere prisnivå, tilstandskrav, trender og udekket etterspørsel.
* **Eventuell test på åpne grupper:** Hvis noen av de aktuelle gruppene er offentlige, kan Apify testes i liten skala.

## Beslutninger / Neste steg

* [ ] Få en liste fra Arve over de mest aktuelle Facebook-gruppene.
* [ ] Sjekke hvilke grupper som er offentlige vs. private, og velge fremgangsmåte (semi-manuelt + AI som hovedspor).
