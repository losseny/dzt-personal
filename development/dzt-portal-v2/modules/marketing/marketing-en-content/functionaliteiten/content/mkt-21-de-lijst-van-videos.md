# MKT-21 De lijst van video's

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigen video's met hun stand: upload, in de rij, uitschrijven, klaar om na te kijken, renderen, klaar of fout.
- **Stand in v1:** achter de flag `content` (true) (MKT-20). `[gecontroleerd]`.
- **Wie:** de eigenaar.
- **Schermen:** `/content` (`lijst`, `content/scherm.js:65-79`), met knop Video toevoegen (`content/scherm.js:69-71`).
- **Routes, functie of taak:** `GET /api/content` (`content/routes.mjs:49-53`).
- **Regels:** hooguit 100 video's, nieuwste eerst (`content/routes.mjs:51`); de kolommen in `LIJST` zonder woorden en knippen (`content/routes.mjs:31`). Het antwoord geeft ook de formaten en de grootte van een deel (`content/routes.mjs:52`). Per video: titel, stand, duur, gerenderde formaten, of het origineel is opgeruimd en bij een upload een voortgangsbalk (`content/scherm.js:73-76`). Zolang er iets bezig is, ververst de lijst elke 5000 ms, alleen als het tabblad zichtbaar is (`content/scherm.js:78`, `content/scherm.js:294`).
- **Gegevens:** leest `content_item`.
- **Toets:** `content/toets.mjs:56`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/content'`, `LIJST` | `content/routes.mjs:49`, `content/routes.mjs:31` |
| `lijst`, `STATUS`, `wacht` | `content/scherm.js:65`, `content/scherm.js:15`, `content/scherm.js:294` |
