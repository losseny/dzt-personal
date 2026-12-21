# MKT-32 Een video verwijderen

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een video met alle renders verwijderen, uit de database en van de schijf.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** knop Verwijderen met een bevestiging in de editor (`content/scherm.js:145`, `content/scherm.js:289-292`); het scherm verwijdert ook zelf een mislukte upload (`content/scherm.js:105`).
- **Routes, functie of taak:** `DELETE /api/content/:id` (`content/routes.mjs:128-135`).
- **Regels:** geweigerd met 409 als de video wordt uitgeschreven of gerenderd en de laatste wijziging minder dan 30 minuten oud is; daarna geldt hij als vastgelopen en mag het wel (`content/routes.mjs:130-131`). Eerst de rij weg, dan de map met `rm` (vijf pogingen, 200 ms ertussen) (`content/routes.mjs:132-133`). Er is geen `row_version`-controle bij verwijderen (`content/routes.mjs:128-135`).
- **Gegevens:** verwijdert uit `content_item`; verwijdert de map van de video.
- **Toets:** `content/toets.mjs:200`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/content/:id'`, `mapVan` | `content/routes.mjs:128`, `content/routes.mjs:29` |
| `verwijder` | `content/scherm.js:289` |
