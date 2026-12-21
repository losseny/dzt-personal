# PUI-31 De PDF van een pakbon

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de PDF van een pakbon openen of printen.
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`pakbon/pakbon.mjs:176`).
- **Schermen:** het nummer in de lijst is de link (`pakbon/scherm.js:6`).
- **Routes, functie of taak:** `GET /api/pakbon/:id/pdf` (`pakbon/pakbon.mjs:175-182`).
- **Regels:** de PDF uit Reports; is die weggehaald, dan opnieuw uit wat vastligt in de vastgelegde taal (`pakbon/pakbon.mjs:177-180`). Bestandsnaam `pakbon-<nummer>.pdf` (`pakbon/pakbon.mjs:95`).
- **Gegevens:** leest `pakbon`, `klant_document`, `project`, `klant`.
- **Toets:** `pakbon/toets.mjs:91`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/pakbon/:id/pdf'` | `pakbon/pakbon.mjs:175` |
