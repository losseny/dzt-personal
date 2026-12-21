# PRJ-19 Een projecttemplate toepassen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de projecttemplates uit de kennisbank lezen (titel "Template: …" met minstens één kop "Fase <nr>: …") en er één op een project toepassen: de fases en taken worden die van de template.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:676`, `werk/projecten.mjs:706`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** Werk, projectpagina, Meer, Soort of template: de templates staan in dezelfde keuzelijst als de soorten (`soortBlad`, `werk/scherm.js:4346-4353`).
- **Routes, functie of taak:** `GET /api/projecttemplates` (`werk/projecten.mjs:675-680`); `POST /api/werkprojecten/:id/vantemplate` (`werk/projecten.mjs:705-730`).
- **Regels:**
  - De lijst toont alleen templates met fases, met het aantal fases en taken (`werk/projecten.mjs:678-679`).
  - Toepassen: `row_version` klopt; niet op een afgerond project; de template-id is 32 hexadecimale tekens en de titel begint met "Template:" (`werk/projecten.mjs:707-711`); zonder fasekop 409 (`werk/projecten.mjs:713`); dezelfde grens als een soort kiezen (`soortVast`, `werk/projecten.mjs:714-715`).
  - Hooguit 20 fases en 200 taken per fase; tekst afgekapt op 300 (`werk/projecten.mjs:712`, `werk/projecten.mjs:721-723`). Audit `project.vantemplate` (`werk/projecten.mjs:728`).
- **Gegevens:** leest `kennis_item`; schrijft `projectfase`, `projectstap` (bron `template`), `projectstap_weg`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets-template.mjs` (in de keten).
- **Zekerheid:** `[gecontroleerd]`; `fasesUitTemplate` in `klus/templates.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projecttemplates'`, `'POST /api/werkprojecten/:id/vantemplate'` | `werk/projecten.mjs:675`, `werk/projecten.mjs:705` |
| `fasesUitTemplate`, `naamVan` | `klus/templates.mjs` |
