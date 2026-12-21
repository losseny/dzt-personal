# KNS-09 Klaar: wat op een klik van de eigenaar wacht

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van wat klaarstaat: mailconcepten, concept-offertes en LinkedIn-leads (akkoord of met een eerste bericht), per soort een groep met teller en per regel een link naar de plek van de klik.
- **Stand in v1:** aan (achter `salesapp`). `[gecontroleerd]`.
- **Wie:** zie KNS-01; de mailconcepten alleen voor de eigenaar (`salesapp/routes.mjs:58`).
- **Schermen:** DZT Sales › Klaar (`salesapp/salesapp.js:325-334`).
- **Routes, functie of taak:** `klaar` (`salesapp/kern.mjs:78-95`) binnen `GET /api/salesapp` (`salesapp/routes.mjs:74`).
- **Regels:** concepten die privé of verborgen zijn vallen weg (`salesapp/kern.mjs:81`); alleen offertes met status `concept` (`salesapp/kern.mjs:86`); leads met status `akkoord` of `bericht` (`salesapp/kern.mjs:91-92`). Nieuwste eerst (`salesapp/kern.mjs:94`). Per groep vijf regels, de rest achter Toon alle (`salesapp/salesapp.js:292`, `salesapp/salesapp.js:316-323`). Versturen gebeurt niet hier (`salesapp/salesapp.js:330`).
- **Gegevens:** via andere lezers: de conceptstapel van Mail, `offerte`, `kantoor_lead`.
- **Toets:** `salesapp/toets.mjs:31` (Klaar zonder privé).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klaar`, `klaarBlok`, `lijstGroep` | `salesapp/kern.mjs:78`, `salesapp/salesapp.js:325`, `salesapp/salesapp.js:316` |
