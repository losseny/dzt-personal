# TPO-05 Hervatten op dezelfde commit (--hervat)

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een rode stap en een oplossing slaat de keten de stappen over die op precies deze commit al groen waren. Zijn daarna alle stappen op deze commit groen, dan zegt de keten groen.
- **Stand in v1:** aan.
- **Wie:** wie `npm run toets` draait.
- **Schermen:** geen scherm; `npm run toets -- --hervat` (`toets-keten.mjs:4`).
- **Routes, functie of taak:** geen route; `toets-keten.mjs:31-38`, `toets-keten.mjs:57`.
- **Regels:**
  - Alleen met een schone werkmap: geeft `git status --porcelain` iets terug, dan stopt het script met exitcode 1 en de reden dat de commit anders niet zegt welke code groen was (`toets-keten.mjs:25`, `toets-keten.mjs:33`).
  - Het script leest alle regels van `logs/toets-tijden.jsonl`; een regel die geen JSON is, valt weg (`toets-keten.mjs:34`).
  - Al groen is een commando met een regel waarin `commit` gelijk is aan de huidige commit, `schoon` waar is en `ok` waar is (`toets-keten.mjs:35`). Er wordt op de tekst van het commando vergeleken, niet op het stapnummer.
  - Die commando's worden overgeslagen; het script meldt hoeveel er al groen waren en hoeveel er te gaan zijn (`toets-keten.mjs:36-37`).
  - Blijft er niets over, dan is dat bij `--hervat` geen fout (`toets-keten.mjs:39`) en volgt direct de eindregel groen.
  - De eindregel groen noemt `hervat: <n> eerder groen` (`toets-keten.mjs:57`).
  - Samen met `--vanaf` of `--alleen` telt de run als gedeeltelijk (`toets-keten.mjs:55-56`).
- **Gegevens:** leest en schrijft `logs/toets-tijden.jsonl`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `commit`, `schoon` | `toets-keten.mjs:25` |
| De set `al` | `toets-keten.mjs:31-38` |
