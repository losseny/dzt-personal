# MLW-34 Oude systeemconcepten in Gmail

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van wat DZT zelf in Gmail zette en daar nog staat, oudste eerst, met per concept wat de route Verwijder nodig heeft. Verwijderen gaat per stuk via Verwijder (MLW-36).
- **Stand in v1:** aan (`mail/routes.mjs:797-801`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; een ander krijgt 404 (`mail/routes.mjs:798`).
- **Schermen:** het portaal, blok Oude systeemconcepten in Gmail onder Concepten (`portaal/portaal.js:2141-2210`).
- **Routes, functie of taak:** `GET /api/v1/concepten/oud` (`mail/routes.mjs:797-801`); `oudeConcepten` (`mail/stapel.mjs:159-172`).
- **Regels:** alleen concepten met stand `draft`, `in_gmail` en een Gmail-id, hooguit 500 (`mail/stapel.mjs:161-162`); alleen wat nog in Gmail staat (`mail/stapel.mjs:163-166`); geen tekst, alleen de eerste 140 tekens als begin (`mail/stapel.mjs:169`). Het antwoord geeft het dagplafond van Verwijder mee (`mail/routes.mjs:800`).
- **Gegevens:** leest `mail_drafts`.
- **Toets:** `mail/toets.mjs:3194-3203`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `oudeConcepten`, `oudeSysteemConcepten` | `mail/stapel.mjs:159`, `portaal/portaal.js:2144` |
