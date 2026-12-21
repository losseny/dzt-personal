# URN-05 Een uur aan een taak of ticket hangen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een uur hangt aan hooguit één projecttaak (`PRO-…`) of één ticket (`SER-…`); de Uren-app biedt een keuzelijst per project.
- **Stand in v1:** aan; geen flag in `koppelTaak` (`uren.mjs:74-96`) of in `GET /api/urentaken` (`urenapp/routes.mjs:163-174`). De toets zet eerst de flag `werk` aan (`urenapp/toets.mjs:856`); waar die flag in de code van de module Werk voor dient, is niet onderzocht `[onbekend]`. Verder `[gecontroleerd]`.
- **Wie:** wie het uur mag schrijven; zonder `werk.gebruiken` alleen een taak of ticket op de eigen naam.
- **Schermen:** Uren-app, veld Taak of ticket (`urenapp/urenapp.js:852-861`, `urenapp/urenapp.js:1152`); geen veld in het venster van Command (`app.js:1063`).
- **Routes, functie of taak:** `GET /api/urentaken?project=` (`urenapp/routes.mjs:163-174`); het schrijven loopt via `koppel` in `POST /api/uren` en `PUT /api/uren/:id` (`server.mjs:703-704`, `server.mjs:715-717`).
- **Regels:** `koppelTaak` (`uren.mjs:74-96`): de sleutel is `PRO-` of `SER-` met een nummer van 1 tot 6 cijfers (`uren.mjs:75-77`); de bestaande koppeling gaat eerst weg (`uren.mjs:78-79`); een projecttaak moet bij hetzelfde project horen (`uren.mjs:83-85`); een ticket mag geen soort `taak` zijn en hoort bij hetzelfde project, of heeft geen project en dan geen klant of dezelfde klant (`uren.mjs:89-93`); een ticket is ook via een alias te vinden (`uren.mjs:90`). De lijst toont open taken en tickets en wat in de laatste 14 dagen klaar is, hooguit 200 rijen (`urenapp/routes.mjs:168-173`).
- **Gegevens:** schrijft `projectstap_uur`, `werk_uur`; leest `projectstap`, `werkitem`, `werk_alias`, `project`.
- **Toets:** `urenapp/toets.mjs:854`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelTaak`, `KOPPEL_SQL`, `'GET /api/urentaken'` | `uren.mjs:74`, `uren.mjs:98`, `urenapp/routes.mjs:163` |
