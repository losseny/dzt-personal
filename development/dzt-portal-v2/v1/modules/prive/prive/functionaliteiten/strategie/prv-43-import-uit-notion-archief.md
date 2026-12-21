# PRV-43 Strategie: import uit het Notion-archief

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de vragen, de adviseurs en de documenten van de oude Notion-pagina van de strategie overnemen uit het Notion-archief in de
  database. Standaard een droogloop die alleen telt.
- **Stand in v1:** aan (script). Het script staat in `scripts/` (module Uitrol en bewaking); de regels om de tekst te lezen staan in deze
  module.
- **Wie:** wie het script draait; het draait als de databaserol van de eigenaar, die als enige het archief leest (`scripts/strategie.mjs:3`).
- **Schermen:** geen.
- **Routes, functie of taak:** `npm run strategie -- import [--echt]` (`package.json:143`, `scripts/strategie.mjs:6-7`); `leesNotionTekst`
  (`strategie/kern.mjs:59-81`), `veld` (`strategie/kern.mjs:84-92`), `statusUitNotion` (`strategie/kern.mjs:95`).
- **Regels:**
  - Herhaalbaar op `notion_id`; een vraag die er al staat krijgt alleen de velden uit Notion opnieuw, het besluit en de status in het
    portaal blijven (`scripts/strategie.mjs:3-4`).
  - In de uitvoer alleen aantallen (`scripts/strategie.mjs:5`).
  - Notion-status Besloten wordt `besloten`; de rest `open` (`strategie/kern.mjs:94-95`).
  - Een regel in de tekst telt als advies als het deel vóór de dubbele punt de naam van een adviseur is; een naam die bij twee
    adviseurs past telt niet (`strategie/kern.mjs:55-66`).
  - De ids van de Notion-bronnen staan hard in het script (`scripts/strategie.mjs:12-16`).
- **Gegevens:** leest `notion_archief` (module Notion-archief); schrijft `strategie_vraag`, `strategie_adviseur`, `strategie_document`.
  De rol van de app mag de laatste twee niet schrijven (`migraties/1297-strategie.sql:49-50`).
- **Toets:** `strategie/toets.mjs:63`, `strategie/toets.mjs:116`.
- **Zekerheid:** `[gecontroleerd]` op de kop van het script en de kern; de rest van `scripts/strategie.mjs` is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesNotionTekst`, `veld`, `statusUitNotion` | `strategie/kern.mjs:59`, `84`, `95` |
| Script | `scripts/strategie.mjs:1` |
