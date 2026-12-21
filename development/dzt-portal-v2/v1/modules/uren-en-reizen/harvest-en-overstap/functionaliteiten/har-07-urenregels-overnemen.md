# HAR-07 Urenregels overnemen

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de urenregels uit Harvest vanaf een datum worden uren in het portaal, in hele minuten, bij de juiste medewerker, het project en de taak. Opnieuw draaien maakt niets dubbel en werkt een gewijzigde regel bij.
- **Stand in v1:** aan, als deel van de import (HAR-01).
- **Wie:** de import (eigenaar van de database).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importeer` (`harvest.mjs:123-150`).
- **Regels:** gelezen uit `/time_entries?per_page=2000&from=<van>` (`harvest.mjs:63`). De duur wordt `hours` maal 60, afgerond (`harvest.mjs:126`); een regel onder 1 of boven 1440 minuten (zoals een lopende timer of 0 minuten) telt als `overgeslagen` (`harvest.mjs:125-127`). Een regel in een vaste week slaat hij over (HAR-08). Medewerker, project en taak op `harvest_id` (`harvest.mjs:137`); ontbreekt er een, dan wordt de regel niet ingevoegd en telt hij als `overgeslagen` (`harvest.mjs:149`). `kwalificatie` wordt `factureerbaar` of `intern` naar `billable` (`harvest.mjs:136`). `vergrendeld` komt uit `is_locked` en `factuur` uit het factuurnummer van Harvest (`harvest.mjs:145-146`). Bij een bestaand `harvest_id` worden medewerker, project, taak, datum, duur, notitie, factureerbaar, kwalificatie, factuur en `harvest` overschreven; `vergrendeld` gaat nooit terug van waar naar onwaar (`harvest.mjs:138-141`). Alleen als duur, datum, notitie, vergrendeld, factuur, project of taak verschillen, gaat `row_version` omhoog en `gewijzigd` naar nu (`harvest.mjs:142-144`). Een ongewijzigde bestaande regel telt als verwerkt (`harvest.mjs:147-148`). Een vergrendelde regel bijwerken mag alleen met `app.import` aan en niet als de runtime-rol (`migraties/007-rechten-runtime-rol.sql:21-26`). De oorspronkelijke decimale uren blijven in `harvest` (`harvest.mjs:124`).
- **Gegevens:** schrijft `uur`; leest `gebruiker`, `project`, `taak`, `uur_week`.
- **Toets:** `toets.mjs:113`, `toets.mjs:118-120`, `toets.mjs:134-136` (geen dubbele uren, een vergrendelde regel bijwerken, geen nieuwe versie als niets verandert); `toets.mjs:86-89` (de runtime kan de uitzondering niet gebruiken).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De lus over `entries`, de upsert | `harvest.mjs:123`, `harvest.mjs:135` |
| De trigger `uur_slot` | `migraties/001-basis.sql:78-86`, `migraties/007-rechten-runtime-rol.sql:21` |
