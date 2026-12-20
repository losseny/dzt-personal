# SAM-13 Release notes op de opdrachtregel tonen

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de laatste release notes als regels JSON in de uitvoer: versie, tijdstip, voor wie, titel, punten en feedback.
- **Stand in v1:** aan (`releases/release.mjs:26-28`). `[gecontroleerd]`.
- **Wie:** wie het script op de server draait, met de eigenaarsrol (`releases/release.mjs:12`).
- **Schermen:** geen scherm; `node releases/release.mjs lijst [n]` (`releases/release.mjs:5`).
- **Routes, functie of taak:** `releases/release.mjs:26-28`.
- **Regels:** zonder getal de laatste tien (`releases/release.mjs:27`). De lijst toont ook de notes voor de eigenaar. Een andere opdracht dan `nieuw` of `lijst` stopt voor de verbinding met de database wordt geopend (`releases/release.mjs:11`).
- **Gegevens:** leest `release`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdracht `lijst` | `releases/release.mjs:26` |
