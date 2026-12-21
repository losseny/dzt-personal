# FAC-28 Lezers voor de ochtendbriefing en Kantoor

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** drie leesfuncties zonder route die andere modules gebruiken: factureerbare uren die nog niet goedgekeurd zijn (per project, voor de ochtendbriefing), de conceptfacturen en de openstaande uitgegeven facturen (voor Kantoor). Geen van de drie geeft bedragen.
- **Stand in v1:** aan (`facturen.mjs:692-714`). `[gecontroleerd]`.
- **Wie:** geen eigen recht. De ochtendbriefing leest de facturen alleen voor de eigenaar met `factuur.lezen` (`server.mjs:626`); `urenNietGoedgekeurd` wordt meegegeven als `goedkeuren` (`server.mjs:632`). Kantoor: de rechten van die module (niet nagelezen).
- **Schermen:** de ochtendbriefing (module Vandaag) en het scherm Kantoor (`kantoor/bronnen.mjs:318-319`, `kantoor/bronnen.mjs:368`).
- **Routes, functie of taak:** `urenNietGoedgekeurd(db, urenVanaf)` (`facturen.mjs:697-704`), `conceptFacturen(db)` (`facturen.mjs:706-709`), `openstaandeFacturen(db)` (`facturen.mjs:711-714`).
- **Regels:**
  - `urenNietGoedgekeurd`: dezelfde voorwaarden als het urenvoorstel (vanaf `UREN_VANAF`, factureerbaar, nacalculatie of Care buiten een contract, geen reisuren binnen een reisbudget, niet op een factuur, niet uit Harvest), maar alleen uren die nog niet vergrendeld zijn; per project het aantal regels en minuten (`facturen.mjs:698-703`).
  - `conceptFacturen`: id, klant en moment van maken van elk concept, oudste eerst (`facturen.mjs:707-708`).
  - `openstaandeFacturen`: uitgegeven facturen van soort factuur zonder betaaldatum met een open bedrag boven nul volgens `OPEN_CENT` (totaal plus uitgegeven creditnota's), op vervaldatum (`facturen.mjs:712-713`, `bank.mjs:128`).
- **Gegevens:** leest `uur`, `project`, `klant`, `taak`, `care_contract`, `factuur`.
- **Toets:** `vandaag/toets.mjs:755` (de regel in de briefing); `toets.mjs:2925-2932` (openstaand met creditnota); `kantoor/toets.mjs` (niet nagelezen).
- **Zekerheid:** `[gecontroleerd]` voor de functies; het gebruik in Vandaag en Kantoor `[onbekend]` buiten de genoemde regels.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `urenNietGoedgekeurd`, `conceptFacturen`, `openstaandeFacturen` | `facturen.mjs:697`, `facturen.mjs:706`, `facturen.mjs:711` |
| `OPEN_CENT` | `bank.mjs:128` |
