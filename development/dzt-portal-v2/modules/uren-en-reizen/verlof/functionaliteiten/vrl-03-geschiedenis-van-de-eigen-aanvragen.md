# VRL-03 De geschiedenis van de eigen aanvragen

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker ziet al zijn aanvragen met wat het was, de stand en de notitie; een open aanvraag heeft de knop Intrekken.
- **Stand in v1:** flag `verlof` (true) voor de eigenaar; voor het team achter `verlof.team` (false).
- **Wie:** iedereen voor wie Verlof aan staat, alleen de eigen aanvragen.
- **Schermen:** Uren-app › Verlof › Geschiedenis (`urenapp/urenapp.js:1602`, tabel `vRijen` op `urenapp/urenapp.js:1535-1540`).
- **Routes, functie of taak:** `GET /api/verlof`, het veld `rijen` (`verlof/routes.mjs:163-165`).
- **Regels:** alle rijen van de gebruiker, over alle jaren en alle standen, nieuwste `van` eerst (`verlof/routes.mjs:146`); de jaarkiezer filtert de geschiedenis niet `[gecontroleerd]` (`urenapp/urenapp.js:1602`). De omschrijving per soort staat in `vWat` (`urenapp/urenapp.js:1517-1522`); de standen Aangevraagd, Goedgekeurd, Afgewezen, Ingetrokken (`urenapp/urenapp.js:1515`). Zonder rijen: "Nog niets aangevraagd." (`urenapp/urenapp.js:1536`). Intrekken alleen bij `aangevraagd` (`urenapp/urenapp.js:1539`, VRL-07).
- **Gegevens:** leest `verlof`.
- **Toets:** geen aparte toets van de geschiedenis gevonden; `verlof/toets.mjs:134` leest de stand na intrekken.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rijenVan`, `RIJ` | `verlof/routes.mjs:146`, `verlof/routes.mjs:135` |
| `vRijen`, `vWat`, `V_STAND` | `urenapp/urenapp.js:1535`, `urenapp/urenapp.js:1517`, `urenapp/urenapp.js:1515` |
