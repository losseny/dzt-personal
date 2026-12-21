# MKT-13 Resultaten per post en per pilaar

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een overzicht van de gepubliceerde posts met hun cijfers en een optelling per pilaar.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen in Marketing.
- **Schermen:** `/marketing#resultaten` (`resultaten`, `marketing/scherm.js:108-123`).
- **Routes, functie of taak:** geen eigen route; de gegevens komen uit `GET /api/marketing` (MKT-03).
- **Regels:** alleen posts met status `gepubliceerd`, de nieuwste eerst (`marketing/scherm.js:110`). Per post de kolommen impressions, reacties, comments, gedeeld en kliks (`marketing/scherm.js:112`, `marketing/scherm.js:116-118`). Per pilaar het aantal posts en de som van impressions en reacties, aflopend op impressions; zonder pilaar onder Zonder pilaar (`marketing/scherm.js:113-114`, `marketing/scherm.js:119-121`). Een leeg cijfer telt als 0 in de som (`marketing/scherm.js:114`). De optelling geldt voor de hooguit 500 posts die `GET /api/marketing` geeft (`marketing/routes.mjs:72`).
- **Gegevens:** leest `marketing_post`, `marketing_pilaar`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `resultaten` | `marketing/scherm.js:108` |
