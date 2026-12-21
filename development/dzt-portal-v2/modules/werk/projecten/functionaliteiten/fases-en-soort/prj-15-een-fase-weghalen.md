# PRJ-15 Een fase weghalen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een fase verwijderen, met de open stappen en taakvoorstellen erin.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:635`).
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het e-mailadres van de eigenaar, `werk/projecten.mjs:636`); het scherm toont de knop ook alleen dan (`baas`, `werk/scherm.js:267`, `werk/scherm.js:2091`).
- **Schermen:** Werk, projectpagina, blad Fase wijzigen, knop Fase weghalen (`werk/scherm.js:2091-2093`).
- **Routes, functie of taak:** `DELETE /api/projectfases/:id` (met `?row_version=`) (`werk/projecten.mjs:634-647`).
- **Regels:** de fase is niet af (`werk/projecten.mjs:638`), komt niet uit een Linear-mijlpaal (`werk/projecten.mjs:639`), er hangt geen werkitem onder (`werk/projecten.mjs:640`) en er staat geen eigen werk in: een taak met bron `hand`, `linear` of `notion`, een status anders dan `todo`, of met wie, datum of prioriteit (`EIGEN_WERK`, `werk/projecten.mjs:157`, `werk/projecten.mjs:641`). De Notion-pagina's van de taken die meegaan komen in `projectstap_weg` (`wegMetFase`, `werk/projecttaken.mjs:114-115`, `werk/projecten.mjs:642`). Audit `projectfase.weg` (`werk/projecten.mjs:645`).
- **Gegevens:** schrijft `projectfase` (delete, de stappen en voorstellen gaan mee via `ON DELETE CASCADE`, `migraties/1281-fase-verhuist-mee.sql`), `projectstap_weg`, `project.row_version`, `audit_event`.
- **Toets:** geen toets gevonden voor het weghalen door de eigenaar; `werk/toets.mjs:443` dekt het blok fases.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/projectfases/:id'`, `EIGEN_WERK`, `wegMetFase` | `werk/projecten.mjs:634`, `werk/projecten.mjs:157`, `werk/projecttaken.mjs:114` |
