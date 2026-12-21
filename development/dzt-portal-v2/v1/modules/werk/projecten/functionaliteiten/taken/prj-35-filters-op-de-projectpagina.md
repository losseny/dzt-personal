# PRJ-35 Filters op de projectpagina

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de taken van een project filteren op tag, op wie (of Niemand) en op stand (Te doen, Bezig, Wacht, Klaar, Over de datum, Deadline binnen 7 dagen). Nog een tik zet een filter uit. Fases met een treffer gaan open.
- **Stand in v1:** aan; alleen in het scherm.
- **Wie:** wie de projectpagina mag zien.
- **Schermen:** Werk, projectpagina, Filter (`werk/scherm.js:2228-2236`); een tik op een tag in de takenlijst zet ook het filter (`werk/scherm.js:4107-4108`).
- **Routes, functie of taak:** geen route; `zetFilter`, `STAND_FILTER`, `metTag` (`werk/scherm.js:2099-2108`, `werk/scherm.js:2140-2151`).
- **Regels:** per project, niet bewaard (`werk/scherm.js:2099`, `werk/scherm.js:2101`). Klare taken staan per fase ingeklapt onder "n klaar", behalve met het filter Klaar (`werk/scherm.js:2164-2166`).
- **Gegevens:** geen; werkt op wat `GET /api/werkprojecten/:id` gaf.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetFilter`, `STAND_FILTER`, `standPast`, `metTag` | `werk/scherm.js:2103`, `werk/scherm.js:2108`, `werk/scherm.js:2144`, `werk/scherm.js:2146` |
