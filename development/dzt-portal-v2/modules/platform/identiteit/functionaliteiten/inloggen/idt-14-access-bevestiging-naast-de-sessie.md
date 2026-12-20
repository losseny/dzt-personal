# IDT-14 Access-bevestiging naast de sessie voor gevoelige routes

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie met de eigen Google-sessie binnen is, telt voor een aantal routes alleen als bevestigd via Access wanneer er op hetzelfde verzoek ook een geldige Access-JWT van dezelfde persoon zit.
- **Stand in v1:** aan (`server.mjs:1595`).
- **Wie:** wie met een eigen sessie werkt.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen eigen route; een stap in de afhandeling van elk verzoek (`server.mjs:1594-1595`).
- **Regels:** Het geldt voor paden die eindigen op `/verstuur`, `/verwijder` of `/herstel` en voor `/api/v1/concepten`, `/api/dagtitels` en `/api/codexpublicatie` (`server.mjs:1595`). `ik.access` wordt dan `true` als `wie` een identiteit met `subject` en `issuer` geeft die niet lokaal is en hetzelfde e-mailadres heeft (`server.mjs:1595`). Wat een route met `ik.access` doet, bepaalt die route zelf (bijvoorbeeld `mail/verstuur.mjs:65`); zie [koppelingen](../../koppelingen.md).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden in de gelezen blokken.
- **Zekerheid:** `[gecontroleerd]` voor de stap zelf; het gebruik per route is niet nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De stap | `server.mjs:1595` |
| `access` in `ik` | `server.mjs:524` |
