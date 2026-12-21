# Bedrijf: gegevens

**Module:** [Bedrijf](bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `bedrijf_gegeven` | Eén gegeven uit het archief: `rubriek` (een van `registratie`, `adres`, `contact`, `contract`, `leverancier`, `adviseur`, `overig`), `label`, `waarde`, `notitie`, `volgorde`, `bron_titel`, `bron_id`, `bron_datum`; uniek op `rubriek` en `label` | `migraties/1250-bedrijfsgegevens.sql:5-16`; terug in `migraties/terug/1250-bedrijfsgegevens.sql:2` | geschreven door `importeer` (`bedrijf/bedrijf.mjs:70-72`); gelezen door `GET /api/bedrijf` (`bedrijf/bedrijf.mjs:94`). De app heeft alleen `SELECT` (`migraties/1250-bedrijfsgegevens.sql:18-22`) |
| `instelling` (sleutel `bedrijf`) | De bedrijfsgegevens uit Beheer als JSON: `naam`, `kvk`, `btw_id`, `adres`, `email`, `telefoon`, `iban`, `bic`, `betaaltermijn_dagen` | `migraties/011-facturen.sql:16-20` | gelezen door `GET /api/bedrijf` (`bedrijf/bedrijf.mjs:93`); geschreven door `PUT /api/instellingen` in module facturen (`facturen.mjs:685`) |
| `notion_archief` | Pagina's en databases uit Notion: `id`, `soort`, `ouder_id`, `titel`, `props`, `tekst`, `bewerkt` | `migraties/1211-notion-archief.sql:6-19` | gelezen door `importeer` met de databaserol `eigenaar` (`bedrijf/bedrijf.mjs:60-62`); de app heeft er geen rechten op (`migraties/1211-notion-archief.sql:41-42`) |

## Eenheden en vaste afspraken

- Alle waarden in `bedrijf_gegeven` zijn tekst; de betaaltermijn uit Beheer wordt tekst met `dagen` erachter (`bedrijf/bedrijf.mjs:83`).
- `bron_datum` is de bewerkdatum van de archiefpagina (`bewerkt`), als `timestamptz` (`bedrijf/bedrijf.mjs:31`, `migraties/1250-bedrijfsgegevens.sql:14`). Het scherm toont alleen de dag (`sales/sales.js:93`).
- `volgorde` is de plek van de rij in de uitkomst van één import, vanaf 0 (`bedrijf/bedrijf.mjs:31`).
- De rubriek `bank` bestaat alleen in het antwoord, uit Beheer; de tabel staat haar niet toe (`bedrijf/bedrijf.mjs:82-83`, `migraties/1250-bedrijfsgegevens.sql:7`).
- `bron_titel` is altijd gevuld (`migraties/1250-bedrijfsgegevens.sql:12`); voor Beheer is het de vaste tekst `BEHEER` (`bedrijf/bedrijf.mjs:9`, `bedrijf/bedrijf.mjs:80`).
