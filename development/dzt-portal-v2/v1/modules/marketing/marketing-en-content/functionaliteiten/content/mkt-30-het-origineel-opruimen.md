# MKT-30 Het origineel opruimen

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het originele videobestand weghalen als de renders klaar zijn; de renders blijven. Daarna kan er niet meer geknipt of gerenderd worden.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** knop Origineel opruimen met een bevestiging, alleen bij `klaar` zolang het origineel er nog is (`it.status === 'klaar' && !it.bron_weg`, `content/scherm.js:271`); daarna de tekst dat opnieuw renderen niet meer kan (`content/scherm.js:247`).
- **Routes, functie of taak:** `POST /api/content/:id/opruimen` (`content/routes.mjs:109-118`).
- **Regels:** alleen bij status `klaar` (`content/routes.mjs:113`) en met de juiste `row_version` (`content/routes.mjs:112`). Eerst `bron_weg = true` in de rij, dan het bestand weg (`content/routes.mjs:114-116`). Een opgeruimd origineel telt niet meer mee voor de 10 GB (`content/routes.mjs:59`) en is niet meer af te spelen (`content/routes.mjs:170`) of te renderen (`content/routes.mjs:87`).
- **Gegevens:** schrijft `content_item.bron_weg`; verwijdert `bron.<soort>`.
- **Toets:** `content/toets.mjs:182`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/content/:id/opruimen'`, `bronVan` | `content/routes.mjs:109`, `content/routes.mjs:30` |
