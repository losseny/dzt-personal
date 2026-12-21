# HRO-06 Een item wijzigen of op klaar zetten

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar wijzigt een item (ook naar een andere map) of zet een open of lopend item met één knop op klaar.
- **Stand in v1:** aan (`hr/routes.mjs:123-139`).
- **Wie:** alleen de eigenaar; Claude via `hr_schrijven` (HRO-11).
- **Schermen:** portaal `/#hr/<id>`: Wijzigen (`portaal/portaal.js:2724`) opent hetzelfde venster als bij toevoegen; Klaar alleen bij `open` of `lopend` (`portaal/portaal.js:2725`).
- **Routes, functie of taak:** `PUT /api/hritem/:id` (`hr/routes.mjs:123`).
- **Regels:**
  - `row_version` verplicht (`hr/kern.mjs:93`); de rij wordt vastgezet en een andere versie geeft 409 (`hr/routes.mjs:126-128`).
  - Alleen de meegestuurde velden veranderen (`hr/routes.mjs:129-130`); `opdracht_id` alleen bij een nieuw item (`hr/kern.mjs:88`).
  - Naar een andere map dan plus of min zonder nieuwe categorie: de categorie vervalt (`hr/routes.mjs:131`).
  - Het scherm stuurt bij Wijzigen en Klaar `bron: 'hand'` mee (`portaal/portaal.js:2699`, `portaal/portaal.js:2725`).
  - Audit `hr.item.wijzig` met map en status (`hr/routes.mjs:137`).
- **Gegevens:** schrijft `hr_item`.
- **Toets:** `hr/toets.mjs:123-125` (409 en alleen de status), `hr/toets.mjs:138` (categorie vervalt).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/hritem/:id'`, `zet` | `hr/routes.mjs:123`, `portaal/portaal.js:2705` |
