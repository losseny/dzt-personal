# PRJ-13 Een fase toevoegen of de standaardfases zetten

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een fase met naam, doel en streefdatum achteraan toevoegen, of op een project zonder fases een vaste set standaardfases zetten.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:593`).
- **Wie:** `werk.gebruiken`; het scherm toont de knoppen niet aan een partner (`werk/scherm.js:2242`, `werk/scherm.js:2245`).
- **Schermen:** Werk, projectpagina: knop + Fase (`werk/scherm.js:2245`, `faseBlad`, `werk/scherm.js:2087-2098`); zonder fases een knop per standaardset (`werk/scherm.js:2241-2244`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/fases` (`werk/projecten.mjs:592-614`).
- **Regels:**
  - `row_version` moet kloppen; niet op een afgerond project (`werk/projecten.mjs:594-595`).
  - Met `standaard`: een sleutel uit `STANDAARD_FASES` met fases (`project`, `nieuwbouw`, `training`), alleen als het project nog geen fases heeft; streefdata blijven leeg (`werk/projecten.mjs:598-601`, `werk/kern.mjs:142-158`).
  - Zonder `standaard`: naam 2 tot 80 tekens, doel hooguit 500, streefdatum een datum of leeg (`werk/projecten.mjs:603-606`).
  - Samen hooguit 99 fases (`werk/projecten.mjs:608`). Audit `projectfase.toegevoegd` (`werk/projecten.mjs:612`).
  - Het scherm geeft elke standaardset die niet `project` heet het label "Training: drie fases", ook `nieuwbouw` (`werk/scherm.js:2244`, `werk/projecten.mjs:389`); zie [knelpunten](../../knelpunten.md).
- **Gegevens:** schrijft `projectfase`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:443`; `werk/toets.mjs:76-79` (standaardfases).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/fases'`, `STANDAARD_FASES` | `werk/projecten.mjs:592`, `werk/kern.mjs:142` |
| `faseBlad` | `werk/scherm.js:2087` |
