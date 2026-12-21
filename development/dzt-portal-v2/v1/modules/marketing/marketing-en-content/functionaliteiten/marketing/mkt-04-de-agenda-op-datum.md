# MKT-04 De agenda op datum

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van de posts met een datum: wat gepland staat en wat gepubliceerd is.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** iedereen die in Marketing mag.
- **Schermen:** `/marketing#agenda` (`agenda`, `marketing/scherm.js:75-88`).
- **Routes, functie of taak:** geen eigen route; de gegevens komen uit `GET /api/marketing` (MKT-03).
- **Regels:** het moment van een post is `gepubliceerd_op`, anders `gepland_op` (`marketing/scherm.js:77`). Gepland zijn de posts die niet gepubliceerd zijn, oplopend; een geplande datum in het verleden krijgt het label Datum voorbij (`marketing/scherm.js:79`, `marketing/scherm.js:82`). Onder Gepubliceerd staan hooguit 50 posts, de nieuwste eerst (`marketing/scherm.js:79`, `marketing/scherm.js:87`). Het scherm telt de posts zonder datum (`marketing/scherm.js:83`, `marketing/scherm.js:86`). Een datum is een plan: er is geen automatische publicatie (`marketing/routes.mjs:8-9`, tekst op het scherm `marketing/scherm.js:84`).
- **Gegevens:** leest `marketing_post` via `GET /api/marketing`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `agenda` | `marketing/scherm.js:75` |
