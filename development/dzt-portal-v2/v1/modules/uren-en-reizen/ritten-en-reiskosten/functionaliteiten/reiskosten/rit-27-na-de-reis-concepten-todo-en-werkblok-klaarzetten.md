# RIT-27 Na de reis: concepten, todo en werkblok klaarzetten

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na de laatste reisdag zet de automaat één keer per reis klaar: hotel en vlucht als concept-declaratie, een dagvergoeding per reisdag, een todo en een werkblok van 30 minuten "Reiskosten invoeren" in de agenda. Een concept telt pas als de medewerker het opslaat. Een reis met vakantie of verlof in de agenda is privé.
- **Stand in v1:** alleen met het beleid `reiskosten.buitenland` op `aan` (`reiskosten.mjs:120`); beginwaarde `schaduw` (`migraties/1270-reiskosten-buitenland.sql:56`). Stand in productie `[onbekend]`.
- **Wie:** geen gebruiker; de taak `reiskosten`.
- **Schermen:** geen eigen scherm. De concepten staan bij de bonnen in Uren met de markering concept (`app.js:1902`); bevestigen is opslaan in het bonvenster (module Declaraties).
- **Routes, functie of taak:** `reiskostenRonde` stap 3 (`reiskosten.mjs:122-172`); het werkblok via `werkblokVoorstel` en `zetWerkblok` in de taak (`server.mjs:1927-1931`); de todo via `maakGesprekTodo` (`reiskosten.mjs:16`, `reiskosten.mjs:159`).
- **Regels:**
  - Een reis die meer dan 21 dagen voorbij is, krijgt niets en de code `te_oud` (`reiskosten.mjs:122-123`).
  - Per ronde hooguit vijf reizen waarvan de laatste dag voor vandaag ligt (`reiskosten.mjs:125-126`).
  - De agenda van de reisdagen moet volledig te lezen zijn, anders later opnieuw (`reiskosten.mjs:127-130`). Staat er een afspraak die op `VRIJ` past, dan is de reis privé en afgehandeld (`reiskosten.mjs:131-133`; `VRIJ` uit `mail/planblok.mjs`).
  - Eén concept per boeking: datum van de boeking, omschrijving met naam en nummer tot 300 tekens, het bedrag of 0, betaald `amex` als de boeking Amex zegt en anders `anders`, met een notitie (munt, aantal passagiers, "Betaalwijze nakijken") (`reiskosten.mjs:138-141`).
  - Een dagvergoeding per dag van de reis met het bedrag uit de instelling `reis_dagtarief`, betaald `prive`; zonder of met 0 als tarief geen dagvergoeding (`reiskosten.mjs:124`, `reiskosten.mjs:142-144`).
  - Nooit een concept in een ingediende of goedgekeurde week (`reiskosten.mjs:146-148`).
  - Idempotent op `bron` (`reis:boeking:<bron>` en `reis:<id>:dag:<datum>`) (`reiskosten.mjs:138`, `reiskosten.mjs:143`, `reiskosten.mjs:149-151`, `migraties/1270-reiskosten-buitenland.sql:13`).
  - De concepten krijgen het project van de reis (`reiskosten.mjs:151`).
  - Todo: titel "Reiskosten <plaatsen> invoeren", markering `reis:<id>`, één keer (`reiskosten.mjs:156-162`).
  - Werkblok: alleen met een mailgesprek en een actor; geen plek of fout wordt vastgelegd en niet opnieuw geprobeerd; een onleesbare agenda wel opnieuw (`reiskosten.mjs:164-170`, `server.mjs:1927-1930`).
  - Afgehandeld als todo en werkblok er zijn (`reiskosten.mjs:171`).
  - Nooit iets versturen of in Gmail wijzigen (`reiskosten.mjs:12`).
- **Gegevens:** leest `reis`, `reis_boeking`, `gebruiker`, `instelling`, `uur_week`; schrijft `declaratie`, `reis`; via andere modules de todo en de agenda.
- **Toets:** `reiskosten-toets.mjs:63-97` (privé, agenda onbekend, ingediende week, concepten, todo en werkblok, één keer per reis).
- **Zekerheid:** `[gecontroleerd]` voor deze code; `maakGesprekTodo`, `werkblokVoorstel` en `zetWerkblok` zijn niet gelezen (module Mail naar werk).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| stap 3 van `reiskostenRonde`, `posten`, de todo, het werkblok | `reiskosten.mjs:122`, `reiskosten.mjs:138`, `reiskosten.mjs:155`, `reiskosten.mjs:164` |
