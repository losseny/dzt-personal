# VRL-07 Een aanvraag intrekken

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker trekt een eigen aanvraag in zolang er nog niet over beslist is.
- **Stand in v1:** flag `verlof` (true) voor de eigenaar; voor het team achter `verlof.team` (false).
- **Wie:** alleen de aanvrager zelf (`verlof/routes.mjs:229`).
- **Schermen:** Uren-app › Verlof › Geschiedenis, knop Intrekken bij een aangevraagde rij, met een bevestiging (`urenapp/urenapp.js:1539`, `urenapp/urenapp.js:1541-1545`).
- **Routes, functie of taak:** `POST /api/verlof/:id` met `actie: 'intrekken'` en `row_version` (`verlof/routes.mjs:220-240`).
- **Regels:** `row_version` moet een geheel getal zijn (`verlof/routes.mjs:224`). De rij wordt vastgezet met `FOR UPDATE` (`verlof/routes.mjs:225`). Een rij van een ander geeft 404 (`verlof/routes.mjs:226`, `verlof/routes.mjs:229`). Een andere `row_version` geeft 409 (`verlof/routes.mjs:227`); een aanvraag die niet meer `aangevraagd` is ook 409 (`verlof/routes.mjs:228`). De stand wordt `ingetrokken`, `beslist_op` leeg, `row_version` plus één (`verlof/routes.mjs:235-236`). Audit `verlof.intrekken` met de stand (`verlof/routes.mjs:237`). Geen belletje bij intrekken (`verlof/routes.mjs:238`). De rij blijft staan: de rol `dzt_uren` mag niet wissen (`migraties/1550-verlof.sql:60`).
- **Gegevens:** schrijft `verlof`, `audit_event`.
- **Toets:** `verlof/toets.mjs:121` (een ander trekt niet in); `verlof/toets.mjs:134` (intrekken door hemzelf); `verlof/toets.mjs:69` (geen DELETE).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/verlof/:id'` | `verlof/routes.mjs:220` |
| `vActie` | `urenapp/urenapp.js:1541` |
