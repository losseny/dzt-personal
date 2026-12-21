# PRJ-25 Een taak weghalen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een open taak verwijderen. Had hij een Notion-pagina, dan krijgt die bij de volgende ronde de status Weg.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:935`).
- **Wie:** alleen de eigenaar (`werk/projecten.mjs:936`); het scherm toont de knop alleen dan (`werk/scherm.js:4229`).
- **Schermen:** Werk, taakvenster, knop Taak weghalen met een bevestiging (`werk/scherm.js:4229-4232`).
- **Routes, functie of taak:** `DELETE /api/projectstappen/:id` (met `?row_version=`) (`werk/projecten.mjs:934-946`), met `weg` (`werk/projecttaken.mjs:106-109`).
- **Regels:** `row_version` klopt; het project is niet afgerond; een klare taak blijft staan (`werk/projecten.mjs:939-941`). Audit `projectstap.weg` met de bron (`werk/projecten.mjs:944`).
- **Gegevens:** schrijft `projectstap` (delete), `projectstap_weg`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:986` (blok projecttaken met Notion).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/projectstappen/:id'`, `weg` | `werk/projecten.mjs:934`, `werk/projecttaken.mjs:106` |
