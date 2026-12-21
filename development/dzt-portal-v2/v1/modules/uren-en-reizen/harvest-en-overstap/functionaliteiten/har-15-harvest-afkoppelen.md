# HAR-15 Harvest afkoppelen

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script dat één keer draait: de laatste import van uren vanaf 1 januari 2026 en van alle facturen, daarna de Harvest-sleutel in de kluis onbruikbaar maken door de bestanden te hernoemen. Tot slot herstart het de server, zodat die zonder sleutel draait.
- **Stand in v1:** eenmalig, als geplande Windows-taak op 28 november 2026 om 07:00 volgens het commentaar (`scripts/harvest-afkoppelen.mjs:2-3`; `overstap.mjs:51`). Of het zo gelopen is, is `[onbekend]`. Het bestand staat in `scripts/` (indeling: module `uitrol-en-bewaking`).
- **Wie:** de geplande taak, als het account dat de kluis kan lezen (`scripts/harvest-afkoppelen.mjs:3`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `scripts/harvest-afkoppelen.mjs:1-54`.
- **Regels:** zonder sleutel logt hij `al_afgekoppeld` en stopt zonder fout (`scripts/harvest-afkoppelen.mjs:22-23`). De import draait als eigenaar van de database, na de migraties (`scripts/harvest-afkoppelen.mjs:24-29`). Faalt de import, dan blijft de sleutel staan en volgt geen herstart (`scripts/harvest-afkoppelen.mjs:31-35`, `scripts/harvest-afkoppelen.mjs:10`). De twee bestanden `uren-harvest-token.dpapi` en `uren-harvest-account.dpapi` krijgen de extensie `.afgekoppeld` (`scripts/harvest-afkoppelen.mjs:41-43`); terugzetten kan door terug te hernoemen (`scripts/harvest-afkoppelen.mjs:6-7`). Faalt het tweede, dan gaat het eerste terug (`scripts/harvest-afkoppelen.mjs:38`, `scripts/harvest-afkoppelen.mjs:45-48`). Daarna stopt en start hij de Windows-taak van de server met een pauze van 2000 ms ertussen (`scripts/harvest-afkoppelen.mjs:51-53`). Volgens het commentaar lezen of schrijven daarna de import, de ronde `harvest-facturen`, de PO-regel en de estimate-import niet meer in Harvest (`scripts/harvest-afkoppelen.mjs:7-8`). Het log bevat alleen tellingen en codes (`scripts/harvest-afkoppelen.mjs:10`, `scripts/harvest-afkoppelen.mjs:20`).
- **Gegevens:** schrijft `uur`, de stamdata, `tarief`, `harvest_factuur`, `audit_event` (via HAR-01 en HAR-10); bestanden in de kluis.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de code; de uitvoering in productie `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Import, hernoemen, herstart | `scripts/harvest-afkoppelen.mjs:28`, `scripts/harvest-afkoppelen.mjs:41`, `scripts/harvest-afkoppelen.mjs:51` |
