# FAC-03 Concept uit goedgekeurde uren van een project

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een project een conceptfactuur maken met alle open factureerbare uren tot en met een datum, of een keuze daaruit. Zonder keuze gaan ook de goedgekeurde ritten (km) en bonnen van dat project mee. De uren zijn daarna gereserveerd.
- **Stand in v1:** aan (`facturen.mjs:327-377`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:328`, `facturen.mjs:200`).
- **Schermen:** knop Voorstel per project in de tab Te factureren (`sales/schermen.js:1502-1507`, `sales/schermen.js:1544`); knop plus Nieuwe factuur, keuze Uit goedgekeurde uren (`sales/schermen.js:1508-1510`). Na het maken opent het scherm de factuur (`sales/schermen.js:1505`).
- **Routes, functie of taak:** `POST /api/facturen` met `project_id` en eventueel `uur_ids` (`facturen.mjs:327`, `facturen.mjs:341-349`). Dezelfde route dient FAC-04 en FAC-05.
- **Regels:**
  - `tot` standaard vandaag in Amsterdam; `project_id` en `uur_ids` moeten geldige id's zijn (`facturen.mjs:329-332`).
  - De klant komt van het project (`facturen.mjs:342-344`).
  - Met `uur_ids` moeten alle gekozen uren nog factureerbaar zijn, anders 409 (`facturen.mjs:345-346`). Ritten en bonnen gaan alleen mee zonder `uur_ids` (`facturen.mjs:347-348`).
  - Uren en ritten zonder tarief en bonnen zonder btw-bedrag gaan niet mee; het antwoord noemt hoeveel (`facturen.mjs:351-353`, `facturen.mjs:376`). Blijft er niets over, dan 400 met de melding dat er uurregels zonder verkooptarief zijn of dat er niets te factureren is (`facturen.mjs:354`).
  - De btw-behandeling en het tarief in basispunten komen van de klant (`facturen.mjs:355-358`, `facturen.mjs:23`).
  - Een uurregel krijgt de omschrijving taak plus notitie, ingekort tot 500 tekens, de minuten, het tarief en het bedrag (`facturen.mjs:360-364`). Een ritregel krijgt `volgorde` 500 plus teller en de omschrijving Reiskosten met bestemming, km en medewerker (`facturen.mjs:365-368`). Een bonregel krijgt `volgorde` 700 plus teller, de omschrijving Kosten en de opslag (`facturen.mjs:369-373`).
  - De reservering: de unieke index `factuur_regel_uur_eenmaal` laat een uur op hooguit één niet-vrijgegeven factuurregel staan (`migraties/011-facturen.sql:66-67`); voor ritten en bonnen gelden eigen indexen (`migraties/017-ritten-export-factuur-amex.sql:35-36`, `migraties/025-bonnen-doorbelasten.sql:8`). Een botsing geeft 409 "deze uren staan al op een andere factuur" (`server.mjs:1648`).
  - Audit `factuur.concept` met de aantallen (`facturen.mjs:375`).
- **Gegevens:** schrijft `factuur`, `factuur_regel`; leest `project`, `klant`, `uur`, `taak`, `gebruiker`, `rit`, `declaratie`, `care_contract`, `instelling`.
- **Toets:** `toets.mjs:596` (FAC-01: twee voorstellen tegelijk op dezelfde uren geven één concept); `toets.mjs:816` (tweede factuur, vaste prijs geeft geen urenfactuur).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen'` (tak project) | `facturen.mjs:341` |
| Knop Voorstel | `sales/schermen.js:1502` |
| Foutvertaling 23505 | `server.mjs:1648` |
