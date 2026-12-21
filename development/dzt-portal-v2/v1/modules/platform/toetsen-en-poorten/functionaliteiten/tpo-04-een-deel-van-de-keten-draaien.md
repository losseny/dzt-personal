# TPO-04 Een deel van de keten draaien (--vanaf en --alleen)

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het zoeken naar een fout kan de keten vanaf een bepaalde stap beginnen of alleen de stappen met een bepaalde tekst draaien. Zo'n run telt niet als groene keten.
- **Stand in v1:** aan.
- **Wie:** wie `npm run toets` draait.
- **Schermen:** geen scherm; `npm run toets -- --vanaf <n|tekst>` en `npm run toets -- --alleen <tekst>` (`toets-keten.mjs:5-6`).
- **Routes, functie of taak:** geen route; `toets-keten.mjs:27-30`, `toets-keten.mjs:39`, `toets-keten.mjs:55-56`.
- **Regels:**
  - `--vanaf` met alleen cijfers is een stapnummer; met tekst is het de eerste stap waarvan het commando die tekst bevat. De stappen met een lager nummer vallen weg (`toets-keten.mjs:29`).
  - `--alleen` houdt alleen de stappen over waarvan het commando de tekst bevat (`toets-keten.mjs:30`).
  - Blijft er geen stap over, dan volgt een kruisje (teken U+2717) en dan `geen stap past bij --vanaf/--alleen` met exitcode 1 (`toets-keten.mjs:39`).
  - De stapnummers blijven die van de volle keten (`toets-keten.mjs:28`).
  - Een run met `--vanaf` of `--alleen` eindigt bij succes met een vinkje (teken U+2713) en dan `<n> stap(pen) groen in <duur> (gedeeltelijk: telt niet als keten groen)` en exitcode 0 (`toets-keten.mjs:55-56`).
  - De stappen van zo'n run komen wel in het tijdenlog, met `ok` (`toets-keten.mjs:48`). `--hervat` leest die regels later mee (zie [TPO-05](tpo-05-hervatten-op-dezelfde-commit.md)).
- **Gegevens:** schrijft `logs/toets-tijden.jsonl`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `arg`, `vanaf`, `alleen` | `toets-keten.mjs:15`, `toets-keten.mjs:27` |
| Het filter op de stappen | `toets-keten.mjs:28-30` |
| De eindregel van een gedeeltelijke run | `toets-keten.mjs:55-56` |
