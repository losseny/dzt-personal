# MKT-15 Pilaren beheren

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de inhoudelijke pijlers waaronder een post valt toevoegen en aan- of uitzetten.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`alleenBaas`, `marketing/routes.mjs:168`, `marketing/routes.mjs:175`).
- **Schermen:** `/marketing#beheer`, blok Pilaren (`marketing/scherm.js:263-266`); het tabblad Beheer staat er alleen voor de eigenaar (`marketing/scherm.js:270`, `marketing/scherm.js:296`).
- **Routes, functie of taak:** `POST /api/marketingpilaren` (`marketing/routes.mjs:167-173`), `PUT /api/marketingpilaren/:id` (`marketing/routes.mjs:174-181`). De lijst komt mee met `GET /api/marketing` (`marketing/routes.mjs:73`).
- **Regels:** een naam van 1 tot 80 tekens, getrimd (`marketing/routes.mjs:169`), uniek in de database (`migraties/1160-marketing.sql:20`). Wijzigen kan alleen `actief` (waar of onwaar, `marketing/routes.mjs:176`); er is geen route om een pilaar te hernoemen of te verwijderen. Een pilaar die uit staat, is niet meer te kiezen (`marketing/routes.mjs:47`); in het formulier blijft hij zichtbaar bij een post die hem al heeft (`marketing/scherm.js:160`). Audit `marketing.pilaar.nieuw` en `marketing.pilaar.actief` (`marketing/routes.mjs:171`, `marketing/routes.mjs:179`). De import uit Notion zet ook pilaren (MKT-18).
- **Gegevens:** schrijft `marketing_pilaar`.
- **Toets:** `marketing/toets.mjs:103`, `marketing/toets.mjs:178`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/marketingpilaren'`, `'PUT /api/marketingpilaren/:id'` | `marketing/routes.mjs:167`, `marketing/routes.mjs:174` |
| `beheer` | `marketing/scherm.js:253` |
