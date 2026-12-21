# PRJ-17 De projectsoort kiezen of wijzigen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een soort kiezen (nieuwe installatie, nieuwbouw, uitbreiding, upgrade, migratie, health check, training, levering, tender, Care-contract). De bestaande fases en stappen worden vervangen door de vaste fases van die soort en per fase de afvinkstappen uit de taaktemplates in de kennisbank.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:733`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** Werk, projectpagina, onder Meer de knop Soort of template, alleen als de soort nog mag wisselen (`werk/scherm.js:2215`, `soortBlad`, `werk/scherm.js:4346-4357`). Het blad meldt welke templates geen stappen gaven (`werk/scherm.js:4355`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/soort` (`werk/projecten.mjs:732-742`), met `zetSoort` (`werk/projecten.mjs:111-138`).
- **Regels:**
  - `row_version` moet kloppen; niet op een afgerond project; de soort moet in `PROJECTSOORTEN` staan (`werk/projecten.mjs:734-736`, `werk/kern.mjs:167-187`).
  - De soort wisselt niet meer als een fase af is of uit Linear komt, als er eigen werk in de taken staat, of als er een taak uit Linear onder een fase hangt (`soortVast`, `werk/projecten.mjs:159-164`).
  - Stappen komen uit `kennis_item` met een titel die met "Template:" begint (`werk/projecten.mjs:116-117`); een regel met alleen een verwijzing wordt "Zie: <titel>", een lege valt weg (`werk/projecten.mjs:115`); hooguit 200 stappen per fase (`werk/projecten.mjs:110`, `werk/projecten.mjs:130`); tekst afgekapt op 300 tekens (`werk/projecten.mjs:132`). Ontbreekt een template, dan komt de fase zonder stappen en staat de naam in `ontbreekt` (`werk/projecten.mjs:128`, `werk/projecten.mjs:137`).
  - Audit `project.soort` met tellingen (`werk/projecten.mjs:740`).
- **Gegevens:** leest `kennis_item`; schrijft `projectfase`, `projectstap` (bron `template`), `projectstap_weg`, `project.soort`, `audit_event`.
- **Toets:** `werk/toets.mjs:563` (blok projectsoort).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/soort'`, `zetSoort`, `soortVast` | `werk/projecten.mjs:732`, `werk/projecten.mjs:111`, `werk/projecten.mjs:159` |
| `PROJECTSOORTEN`, `stappenUit` | `werk/kern.mjs:167`, `klus/templates.mjs` |
