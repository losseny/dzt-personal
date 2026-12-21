# LRN-10 Vijf vragen aanvullen bij bestaande stukken

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk stuk zonder vragen dat nog niet gelezen is, krijgt vijf open vragen met een antwoordrichting, gemaakt door het model zonder gereedschap en gekeurd in code.
- **Stand in v1:** aan, alleen met de opdrachtregel `npm run learning -- vragen [--droog]` (`scripts/learning.mjs:97-106`) `[gecontroleerd]`.
- **Wie:** leest als de eigenaar, schrijft als de stagiair zelf (`learning/stof.mjs:447-469`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `vragenAanvullen` (`learning/stof.mjs:447-469`), `vragenPrompt` (`learning/stof.mjs:430-438`), `keurVragen` (`learning/stof.mjs:93-102`).
- **Regels:** precies vijf vragen, elk beginnend met een vraagwoord en eindigend op een vraagteken, met een richting van tien tot zeshonderd tekens; geen link, wachtwoord, klantnaam of getal zonder bron (`learning/stof.mjs:93-102`). Hooguit twee pogingen per stuk (`learning/stof.mjs:455`). Idempotent: alleen waar `vragen IS NULL`, ook bij het schrijven (`learning/stof.mjs:465`). `--droog` telt alleen (`learning/stof.mjs:451`).
- **Gegevens:** leest en schrijft `learning.stuk.vragen`; leest `klant`.
- **Toets:** `learning/toets.mjs:84` (de vijf vragen), `learning/toets.mjs:628` (blok vijf vragen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vragenAanvullen`, `vragenPrompt`, `pakVragen` | `learning/stof.mjs:447`, `learning/stof.mjs:430`, `learning/stof.mjs:440` |
| CLI `vragen` | `scripts/learning.mjs:97` |
