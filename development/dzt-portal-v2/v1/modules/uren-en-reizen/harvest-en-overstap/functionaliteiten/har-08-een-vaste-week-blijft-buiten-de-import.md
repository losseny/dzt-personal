# HAR-08 Een vaste week blijft buiten de import

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een week die in het portaal is ingediend of goedgekeurd, verandert niet meer door Harvest: een Harvest-regel die in zo'n week valt of viel, slaat de import over en telt hij apart.
- **Stand in v1:** aan, als deel van de import (HAR-01).
- **Wie:** de import (eigenaar van de database).
- **Schermen:** geen scherm; het aantal staat als `week_vast` in de telling op de opdrachtregel (`harvest.mjs:65`, `harvest.mjs:207`).
- **Routes, functie of taak:** `importeer` (`harvest.mjs:128-134`).
- **Regels:** een regel wordt overgeslagen als in `uur_week` met status `ingediend` of `goedgekeurd` staat: de week waarin de bestaande regel met dat `harvest_id` nu valt, of de week van de medewerker waarin de nieuwe datum valt (`harvest.mjs:130-133`). De week begint op maandag via `date_trunc('week', ...)` (`harvest.mjs:131-132`). De regel wordt dan niet bijgewerkt en niet ingevoegd (`harvest.mjs:134`).
- **Gegevens:** leest `uur_week`, `uur`, `gebruiker`.
- **Toets:** `toets.mjs:534-542`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De query `vast` | `harvest.mjs:130` |
| De weekstatus | `migraties/009-uren-week.sql:7` |
