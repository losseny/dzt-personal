# PRJ-20 Bewaar als template

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de fases en de tekst van de taken van een project bewaren als nieuw kennisitem "Template: <naam>" (soort Procedure), zodat het team hem in Learning bijhoudt en op een volgend project kan kiezen.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:688`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** Werk, projectpagina, Meer, knop Bewaar als template als het project fases heeft (`werk/scherm.js:2216`, `bewaarTemplateBlad`, `werk/scherm.js:4372-4379`). De uitleg in het blad noemt Notion (`werk/scherm.js:4375`); de code schrijft in `kennis_item` (`werk/projecten.mjs:684`, `werk/projecten.mjs:699`); zie [verschillen](../../verschillen-documentatie-en-code.md).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/template` (`werk/projecten.mjs:687-702`).
- **Regels:** naam 3 tot 80 tekens (`werk/projecten.mjs:689-690`); een template met die naam bestaat nog niet (`werk/projecten.mjs:691`); hooguit 10 in de laatste 24 uur voor het hele team, geteld in `audit_event` (`werk/projecten.mjs:692`); het project heeft fases met taken (`werk/projecten.mjs:697`). Alleen tekst van fases en taken, nooit wie, datum, klant of opmerkingen (`werk/projecten.mjs:685`, `werk/projecten.mjs:695-698`). Audit `project.template` (`werk/projecten.mjs:700`).
- **Gegevens:** leest `project`, `projectfase`, `projectstap`, `audit_event`; schrijft `kennis_item` via `bewaarKennis` (`learning/kennis.mjs`), `audit_event`.
- **Toets:** `werk/toets-template.mjs`.
- **Zekerheid:** `[gecontroleerd]`; `projectTemplateTekst` en `bewaarKennis` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/template'` | `werk/projecten.mjs:687` |
| `projectTemplateTekst`, `bewaarKennis` | `klus/templates.mjs`, `learning/kennis.mjs` |
