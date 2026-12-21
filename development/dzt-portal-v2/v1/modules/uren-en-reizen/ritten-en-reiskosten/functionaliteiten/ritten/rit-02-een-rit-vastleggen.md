# RIT-02 Een rit vastleggen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker legt per agendapunt of per dag vast hoe hij er kwam (vervoer), waarmee betaald is, eventueel km (heen en terug samen) en een bedrag, met bestemming, project en toelichting. Een rit "geen reis" betekent online of thuis.
- **Stand in v1:** aan; geen flag in de route (`ritten.mjs:212-221`).
- **Wie:** `rit.eigen`, altijd voor zichzelf (`ritten.mjs:213`, `ritten.mjs:216-217`).
- **Schermen:** Command: Online en het ritvenster in Mijn uren (RIT-05, RIT-06), Ritten nalopen (RIT-10). De Uren-app schrijft een rit bij een uur via `POST /api/urenstuk` (module Uren, URN-28) en niet via deze route.
- **Routes, functie of taak:** `POST /api/ritten` (`ritten.mjs:212`); de keuring `ritInvoer` (`ritten.mjs:25-43`).
- **Regels:**
  - `datum` is een datum; `vervoer` een van `eigen_auto`, `zaak_auto`, `huurauto`, `ov`, `fiets_lopen`, `meegereden`, `vliegtuig`, `geen`, `anders` (`ritten.mjs:17`, `ritten.mjs:26-27`).
  - `betaald` is standaard `geen` en een van `geen`, `prive`, `amex`, `zakelijk`, `tankpas`, `ns_business`, `anders` (`ritten.mjs:19`, `ritten.mjs:28-29`).
  - Vervoer `geen`: dan ook betaald `geen` en geen km (`ritten.mjs:30`).
  - Eigen auto: betaald moet `geen` zijn; de km-vergoeding gaat vanzelf, parkeren of tol is een bon (`ritten.mjs:31-34`).
  - Vliegtuig: geen km (`ritten.mjs:35`).
  - Km in hectometers, een geheel getal van 1 tot en met 20000 (0,1 tot 2.000 km) of leeg (`ritten.mjs:36`).
  - Bedrag in hele centen als tekst: verplicht en niet 0 bij `prive`, `amex`, `zakelijk` en `anders`; leeg bij `geen`; optioneel bij `tankpas` en `ns_business` (`ritten.mjs:21-22`, `ritten.mjs:37-38`).
  - `agenda_id` hooguit 300 tekens; `agenda_titel` en `bestemming` hooguit 200, `notitie` hooguit 500 (`ritten.mjs:39`, `ritten.mjs:41`).
  - De week moet open zijn: niet ingediend en niet goedgekeurd (`ritten.mjs:215`, `uren.mjs:39-44`).
  - Eén rit per agendapunt en één rit per dag zonder agendapunt; een tweede geeft 409 (`ritten.mjs:177`, `ritten.mjs:217`, `migraties/016-ritten.sql:24-25`).
  - Na het schrijven zoekt de server een Amex-afschrijving om te koppelen (`ritten.mjs:218`, RIT-22).
  - Audit `rit.aangemaakt` met datum, vervoer en betaald (`ritten.mjs:219`).
  - De database dwingt dezelfde regels af met CHECK's (`migraties/016-ritten.sql:12-21`, `migraties/601-rit-betaalwijzen.sql:5-13`, `migraties/1154-rit-vliegtuig.sql:3-4`).
  - Een POST vraagt een Idempotency-Key (`server.mjs:1133`).
- **Gegevens:** schrijft `rit`; leest `uur_week`; via RIT-22 `amex_transactie`, `declaratie`.
- **Toets:** `toets.mjs:2052-2066` (keuring, één per agendapunt en per dag); `toets.mjs:2085-2088` (ingediende week); `toets.mjs:1988-2001` (betaalwijzen per vervoer); `toets.mjs:1387-1392` (vliegtuig zonder km).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/ritten'`, `ritInvoer`, `VERVOER`, `BETAALD`, `BEDRAG_OPTIONEEL`, `dubbel`, `weekOpen` | `ritten.mjs:212`, `ritten.mjs:25`, `ritten.mjs:17`, `ritten.mjs:19`, `ritten.mjs:21`, `ritten.mjs:177`, `uren.mjs:39` |
