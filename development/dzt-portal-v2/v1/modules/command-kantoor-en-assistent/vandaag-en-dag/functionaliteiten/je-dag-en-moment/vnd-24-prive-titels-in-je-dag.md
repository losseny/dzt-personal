# VND-24 Privé-titels in Je dag

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de titels die het dagplan weglaat (privé, sport, eigen afspraken, reis, de avond) komen apart, alleen voor de eigen tijdlijn van de eigenaar.
- **Stand in v1:** aan (`dag/routes.mjs:953-960`).
- **Wie:** alleen de eigenaar en alleen met een echte Access-inlog; lokaal en het agent-account krijgen 403 (`dag/routes.mjs:954-955`, `server.mjs:1595`).
- **Schermen:** de tijdlijn van Je dag (`app.js:3641`, `app.js:3669`).
- **Routes, functie of taak:** `GET /api/dagtitels` (`dag/routes.mjs:953`); `titelsVan` (`vandaag/moment.mjs:157`).
- **Regels:**
  - Alleen vandaag (`dag/routes.mjs:956`).
  - Nooit in de kopie op het toestel: de app haalt hem met `fetch` en `no-store`; het pad staat in `NIET_LOKAAL` (`app.js:3641`, `app.js:6977`).
  - Een dubbel op hetzelfde begin pakt de eerste titel (`vandaag/moment.mjs:155`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets-moment.mjs:130`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/dagtitels`, `titelsVan` | `dag/routes.mjs:953`, `vandaag/moment.mjs:157` |
