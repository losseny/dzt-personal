# HAR-13 De nummerreeks loopt door op Harvest

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het hoogste numerieke factuurnummer in het Harvest-archief bepaalt waar de factuurnummers van het portaal verdergaan. Zonder ingelezen Harvest-facturen geeft het portaal geen nummer uit.
- **Stand in v1:** aan. De uitgifte zelf hoort bij de module `facturen` (`facturen.mjs:520-524`).
- **Wie:** de import levert het archief; de uitgifte is van de module `facturen`.
- **Schermen:** geen scherm in deze module; de overstapcheck toont de stand (HAR-17, punt `nummering`).
- **Routes, functie of taak:** `hoogsteNummer` (`harvest.mjs:170-171`), teruggegeven door `importeerFacturen` (`harvest.mjs:188`).
- **Regels:** alleen nummers die helemaal uit cijfers bestaan tellen; een nummer met letters zoals een versie telt niet (`harvest.mjs:170-171`). De uitgifte leest het hoogste nummer met een eigen query op `harvest_factuur` en gebruikt één doorlopende teller `factuur_teller` met `jaar` 0 die nooit onder dat nummer komt (`facturen.mjs:520-524`, `migraties/1317-harvest-facturen.sql:5-6`). Het archief is nooit te wissen door de runtime (`migraties/1317-harvest-facturen.sql:27-29`).
- **Gegevens:** leest `harvest_factuur`; `factuur_teller` (module `facturen`).
- **Toets:** `toets.mjs:143` (`hoogsteNummer`); `toets.mjs:660-661`, `toets.mjs:672` (geen nummer zonder archief; het volgende nummer na het hoogste).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `hoogsteNummer` | `harvest.mjs:171` |
| De uitgifte | `facturen.mjs:520` |
