# CAR-07 Verbruik van de bundel en meerwerk berekenen

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per periode van een contract rekent het systeem hoeveel uren er op het project gemaakt zijn, hoeveel daarvan binnen de inbegrepen uren vallen en welke uren (of delen van uren) meerwerk worden.
- **Stand in v1:** aan (`care.mjs:22-54`). `[gecontroleerd]`.
- **Wie:** geen eigen recht; gebruikt door CAR-01, CAR-08 en door Werk (`werk/routes.mjs:340-346`, alleen met `factuur.lezen`).
- **Schermen:** geen eigen scherm; de uitkomst staat in Facturen, Care-contracten (CAR-01) en bij een ticket in Werk.
- **Routes, functie of taak:** functies `periodes` (`care.mjs:23-30`) en `verdeling` (`care.mjs:36-54`).
- **Regels:** een periode duurt 1, 3 of 12 maanden vanaf `van`; de laatste periode eindigt op `tot` als die eerder valt; hooguit 600 periodes (`care.mjs:15`, `care.mjs:25-27`). De naam is de maand, `Q<n> <jaar>` of het jaar (`care.mjs:19-20`). `verdeling` telt de uren van het project in de periode zonder kwalificatie `intern`; vóór `UREN_VANAF` alleen uren met `harvest_id`, vanaf `UREN_VANAF` alleen uren zonder (`care.mjs:37-42`). De ruimte is `inbegrepen_min` plus de minuten van negatieve uren (correcties) (`care.mjs:44`). Positieve uren tellen op datum en id tegen de ruimte; wat erboven valt, telt op de minuut (`care.mjs:47-49`). Meerwerk wordt het alleen als het uur niet al op een factuurregel staat, van na de overstap is en de kwalificatie `factureerbaar` heeft (`care.mjs:51`). `open_goedkeuring` telt de uren van na de overstap die niet vergrendeld zijn (`care.mjs:53`). `UREN_VANAF` is `2026-11-28` (`facturen.mjs:84-87`).
- **Gegevens:** leest `uur`, `taak`, `factuur_regel`.
- **Toets:** `toets.mjs:2960-2968` (een Harvest-uur na de overstap telt niet; een inbegrepen uur wordt geen meerwerk), `toets.mjs:870-879` (overstap).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `periodes`, `verdeling`, `MAANDEN`, `plusMaanden` | `care.mjs:23`, `care.mjs:36`, `care.mjs:15`, `care.mjs:17` |
| `UREN_VANAF` | `facturen.mjs:87` |
