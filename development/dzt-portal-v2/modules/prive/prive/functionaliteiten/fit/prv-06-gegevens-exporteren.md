# PRV-06 Fit: gegevens exporteren

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alle Fit-gegevens van de eigenaar als één JSON-bestand downloaden.
- **Stand in v1:** achter de flag `cc.fit` (false, `migraties/502-fit.sql:159`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#fit`, de link Mijn gegevens exporteren (`app.js:9893`).
- **Routes, functie of taak:** `GET /api/fitexport` (`fit/routes.mjs:53-57`).
- **Regels:** de export is wat `read` geeft: plan, trainingen met agendakoppelingen, check-ins en de stand van de agenda
  (`fit/opslag.mjs:65-78`); bestandsnaam `fit-2027-export.json`, type `application/json` (`fit/routes.mjs:56`).
- **Gegevens:** leest `personal_fit.programs`, `sessions`, `calendar_links`, `checkins`, `sync_state`.
- **Toets:** `fit/toets.mjs:103`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/fitexport'` | `fit/routes.mjs:53` |
