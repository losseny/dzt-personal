# HAR-04 Klanten, taken en projecten overnemen

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** klanten, taken en projecten uit Harvest komen erbij als ze nieuw zijn. Een bestaande klant of een bestaand project houdt wat in het portaal staat; alleen de bewaarde kopie van Harvest wordt bijgewerkt. Een taak wordt wel bijgewerkt.
- **Stand in v1:** aan, als deel van de import (HAR-01).
- **Wie:** de import (eigenaar van de database).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importeer` (`harvest.mjs:79-102`).
- **Regels:** klanten uit `/clients`, taken uit `/tasks`, projecten uit `/projects`, elk met `per_page=2000` (`harvest.mjs:57-59`). Een klant: naam, adres, valuta (standaard EUR), actief, `harvest_id`, `harvest`; bij een bestaand `harvest_id` alleen `harvest` bijwerken (`harvest.mjs:80-84`). Een taak: naam, factureerbaar (standaard waar), actief; bij een bestaand `harvest_id` worden naam, factureerbaar, actief en `harvest` overschreven (`harvest.mjs:88-91`). Een project komt onder de klant met dat `harvest_id`, of onder de klant waarin die is samengevoegd (`samengevoegd_in`) (`harvest.mjs:95-97`); bij een bestaand `harvest_id` alleen `harvest` bijwerken (`harvest.mjs:97-99`). Een project waarvan de klant niet bestaat, wordt niet ingevoegd en telt als `overgeslagen` (`harvest.mjs:101`). Een lege projectcode wordt leeg (`harvest.mjs:100`).
- **Gegevens:** schrijft `klant`, `taak`, `project`; leest `klant.samengevoegd_in`.
- **Toets:** `toets.mjs:120-133` (een bestaand project en een bestaande klant blijven zoals in het portaal).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Klanten, taken, projecten | `harvest.mjs:79`, `harvest.mjs:87`, `harvest.mjs:94` |
| `samengevoegd_in` | `migraties/1282-integrator-per-project.sql:9` |
