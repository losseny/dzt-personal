# FAC-14 Een factuur uitgeven

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een concept wordt een factuur: hij krijgt het volgende nummer uit de reeks, de datum van vandaag, een vervaldatum, een vaste kopie van alle gegevens (snapshot), een PDF en de sha256 van die PDF. Alles in één transactie; daarna is de factuur onveranderlijk. Een minuut later volgt een lichte back-up van de factuurtabellen.
- **Stand in v1:** aan (`facturen.mjs:497-550`). De back-up na uitgeven is alleen aangesloten als de server niet op `UREN_PG` draait (`server.mjs:1765`). `[gecontroleerd]`.
- **Wie:** `factuur.uitgeven` (`facturen.mjs:499`).
- **Schermen:** knop Uitgeven op een concept: slaat eerst de kop op, vraagt bevestiging en opent daarna bij gekoppelde Gmail meteen het mailvenster (behalve bij een creditnota) (`sales/schermen.js:1957-1963`).
- **Routes, functie of taak:** `POST /api/facturen/:id/uitgeven` (`facturen.mjs:498`); daarna `naUitgeven` (`facturen.mjs:548`), in productie `planFactuurBackup` (`server.mjs:1765`, `backup.mjs:239-245`).
- **Regels:**
  - Een tweede uitgifte wacht hooguit 5 seconden op een slot en krijgt dan een fout (`facturen.mjs:500-501`).
  - Alleen een concept, anders 409 met de huidige status (`facturen.mjs:502-504`).
  - De bedrijfsgegevens naam, adres, KvK, btw-id en IBAN moeten ingevuld zijn, anders 409 met wat ontbreekt (`facturen.mjs:61`, `facturen.mjs:506-509`).
  - Pas vanaf `UITGIFTE_VANAF` (`2026-11-28`), anders 409 (`facturen.mjs:84`, `facturen.mjs:510`).
  - De klant moet een factuuradres (of adres), een juridische naam en een KvK-nummer of btw-nummer hebben; bij btw verlegd een btw-nummer; anders 409 (`facturen.mjs:511-517`).
  - Een factuur zonder regels geeft 409 (`facturen.mjs:518-519`).
  - Het nummer: er moet minstens één Harvest-factuur met een numeriek nummer zijn ingelezen, anders 409 (`facturen.mjs:521-522`). De teller met jaar 0 wordt het hoogste van de eigen teller en het hoogste Harvest-nummer, plus een (`facturen.mjs:523-525`).
  - De vervaldatum is de factuurdatum plus de betaaltermijn van de klant, anders die uit de bedrijfsgegevens, anders 30 dagen (`facturen.mjs:526`).
  - De snapshot bevat factuur, klant (met de juridische naam als naam), bedrijf, project, de weergaveregels, de bronregels en de totalen (`facturen.mjs:529-534`).
  - De PDF wordt gemaakt uit de snapshot (FAC-17) en de sha256 berekend; faalt de PDF, dan valt de hele transactie terug en is het nummer niet gebruikt (`facturen.mjs:497`, `facturen.mjs:535-538`).
  - Bij een creditnota met herfactureren komen de bronregels vrij die achter de gecrediteerde regels staan (FAC-18) (`facturen.mjs:539-546`).
  - Audit `factuur.uitgegeven` met nummer, totaal en sha256 (`facturen.mjs:547`).
  - De database dwingt af dat een uitgegeven factuur nummer, datum, PDF en snapshot heeft (`migraties/011-facturen.sql:49`) en daarna niet verandert, behalve de velden voor overdracht en betaling (`migraties/1375-harvest-betaald-portaal.sql:20-32`).
  - De back-up: een minuut na uitgeven `factuur`, `factuur_regel` en `factuur_teller`, versleuteld, de 30 nieuwste (`backup.mjs:237-245`).
- **Gegevens:** schrijft `factuur`, `factuur_teller`, `factuur_regel` (alleen `vrij` bij credit); leest `instelling`, `klant`, `harvest_factuur`, `project`.
- **Toets:** `toets.mjs:641-662` (grenzen, juridische naam, de reeks); `toets.mjs:729` (onveranderlijk); `toets.mjs:2911` (tweede uitgifte en het slot).
- **Zekerheid:** `[gecontroleerd]`; `backup.mjs` is alleen op regels 236-250 gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen/:id/uitgeven'` | `facturen.mjs:498` |
| `BEDRIJF_VERPLICHT`, `UITGIFTE_VANAF` | `facturen.mjs:61`, `facturen.mjs:84` |
| Trigger `factuur_slot` (laatste versie) | `migraties/1375-harvest-betaald-portaal.sql:20` |
| `planFactuurBackup` | `backup.mjs:239` |
