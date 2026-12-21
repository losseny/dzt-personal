# HOM-42 Een publicatie van Codex goed- of afkeuren

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Bovenaan Feedback staan gereviewde commits die op een Ja van de eigenaar wachten, met Ja, publiceren en Nee.
- **Stand in v1:** aan als blok; het scherm toont een andere tekst als de route meldt dat de schakelaar uit staat (`portaal/portaal.js:1583-1597`). `[gecontroleerd]`; de schakelaar zelf is niet gelezen.
- **Wie:** Wie `ik.command` heeft.
- **Schermen:** `/#feedback`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/codexpublicatie`, `POST /api/codexpublicatie` met `{ id, sha, besluit }` (`portaal/portaal.js:1582`, `portaal/portaal.js:1589`).
- **Regels:** Alleen rijen met de stand `gereviewd` (`portaal/portaal.js:1585`). Zonder zulke rijen staat het blok er niet (`portaal/portaal.js:1586`).
- **Gegevens:** Leest en schrijft via de module Codex.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `cxBlok` | `portaal/portaal.js:1584` |
