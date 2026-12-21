# FAC-01 Te factureren per project

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een samenvatting per project van wat nog gefactureerd kan worden tot en met een datum: aantal uurregels en minuten, ritten en km, bonnen en het bedrag. Regels zonder tarief en bonnen zonder btw-bedrag worden geteld maar niet in het bedrag opgenomen.
- **Stand in v1:** aan; geen flag in de route (`facturen.mjs:226-252`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:227`, `facturen.mjs:199`); het scherm haalt de lijst alleen op met `factuur.schrijven` (`sales/schermen.js:1478`).
- **Schermen:** tab Te factureren in Facturen, tabel Goedgekeurde uren met per project de knop Voorstel (`sales/schermen.js:1536-1547`); de teller op de tab (`sales/schermen.js:1488`, `sales/schermen.js:1534`); de actielijst op Geld (`sales/schermen.js:1047`, `sales/schermen.js:1087`); de ochtendbriefing leest dezelfde route (`vandaag/open.mjs:545`).
- **Routes, functie of taak:** `GET /api/factureerbaar` (`facturen.mjs:226`); de selectie `openUren` (`facturen.mjs:168-181`); ritten via `openRitten` (`ritten.mjs:60`) en bonnen via `openBonnen` (`declaraties.mjs:47`).
- **Regels:**
  - `tot` is standaard vandaag in Amsterdam en moet een datum zijn (`facturen.mjs:228-229`, `facturen.mjs:88`).
  - Een uurregel telt mee als hij vergrendeld (goedgekeurd) is, niet op een factuur staat (`u.factuur IS NULL`), niet uit Harvest komt, de kwalificatie `factureerbaar` heeft en het project het facturatiemodel `nacalculatie` of `care` heeft (`facturen.mjs:173`).
  - Alleen uren vanaf `UREN_VANAF` (`2026-11-28`) en tot en met `tot` (`facturen.mjs:174`, `facturen.mjs:84-87`).
  - Uren op de taak `Travel hours` vallen weg als het project een reisbudget heeft (`facturen.mjs:176`).
  - Een uur dat al op een niet-vrijgegeven factuurregel staat, valt weg (`facturen.mjs:177`).
  - Een uur binnen de looptijd van een Care-contract op hetzelfde project valt weg; dat factureert de module Care (`facturen.mjs:178-180`).
  - Het bedrag per uur is minuten maal tarief gedeeld door 60, één keer afgerond (`facturen.mjs:90`, `geld.mjs:53-57`); ritten met `kmBedrag` (`facturen.mjs:241`); bonnen met `doorbelastBedrag` en de opslag uit `instelling` `bon_opslag` (`facturen.mjs:244-248`, `declaraties.mjs:39-41`).
  - De lijst is gesorteerd op klantnaam (`facturen.mjs:251`).
- **Gegevens:** leest `uur`, `project`, `klant`, `taak`, `gebruiker`, `factuur_regel`, `care_contract`, `rit`, `declaratie`, `instelling`.
- **Toets:** `toets.mjs:578-595` (open regels, grens van de overstap); `toets.mjs:882-884` (uren na het einde van een Care-contract).
- **Zekerheid:** `[gecontroleerd]` voor de route en de uurselectie; de selectie van ritten en bonnen staat in de modules Ritten en Declaraties en is daar niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/factureerbaar'`, `openUren`, `bedragVan` | `facturen.mjs:226`, `facturen.mjs:168`, `facturen.mjs:90` |
| Tab Te factureren | `sales/schermen.js:1536` |
