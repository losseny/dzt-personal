# Verlof: gegevens

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `verlof` | Eén aanvraag: `gebruiker_id`, `soort` (`vakantie`, `vrij`, `overwerk`), `van`, `tot`, `deel` (`dag`, `ochtend`, `middag`), `dag_min`, `duur_min`, `van_saldo`, `notitie`, `status` (`aangevraagd`, `goedgekeurd`, `afgewezen`, `ingetrokken`), `beslist_op`, `gemaakt`, `gewijzigd`, `row_version` | `migraties/1550-verlof.sql:18-37`; indexen `migraties/1550-verlof.sql:38-41` | geschreven door `verlof/routes.mjs` (213, 236) en `scripts/proef.mjs:144` (proefgegevens); gelezen door `verlof/routes.mjs`, `urenapp/herinnering.mjs:26` |
| `hr_medewerker` | De HR-map; deze module leest `gebruiker_id`, `naam`, `contract_min`, `verlofrecht_min`, `start`, `eind`, `actief` | `migraties/1323-hr.sql:7`; kolommen `contract_min` en `verlofrecht_min` in `migraties/1550-verlof.sql:11-13` | gelezen door `verlof/routes.mjs:137-138`, `verlof/beheer.mjs:15`; geschreven door de module HR (`hr/routes.mjs:68-71`, `hr/routes.mjs:98-99`) |
| `uur` | De geschreven uren; de som per week voor het overwerk | `migraties/001-basis.sql:57` | alleen gelezen (`verlof/routes.mjs:151-152`); module Uren is eigenaar |
| `gebruiker` | Naam en e-mail van de aanvrager; ontvanger van het belletje | `migraties/001-basis.sql:5` | alleen gelezen (`verlof/routes.mjs:168`, `verlof/routes.mjs:186`, `verlof/routes.mjs:225`) |
| `inbox` | Het belletje, soort `verlof`, app `uren`, pad `#verlof`, sleutel `verlof:<id>` of `verlofuit:<id>` | `migraties/1080-inbox.sql:5`; soort `verlof` in `migraties/1550-verlof.sql:43-51` | geschreven door `verlof/routes.mjs:167-169` |
| `feature_flag` | `verlof` en `verlof.team` | `migraties/006-koppelingen-en-flags.sql:3`; rijen in `migraties/1550-verlof.sql:53-56` | gelezen via `vlag` (`hulp.mjs:33`); geschreven door `verlof/beheer.mjs:13` en `scripts/proef.mjs:141` |
| `audit_event` | `verlof.aanvraag`, `verlof.goedkeuren`, `verlof.afwijzen`, `verlof.intrekken` | `migraties/004-audit-en-idempotentie.sql:3` | geschreven via `audit` (`hulp.mjs:18-20`) |
| `command_receipt` | De bon per Idempotency-Key van elke POST | `migraties/004-audit-en-idempotentie.sql:21` | via `muteer` (`server.mjs:1133-1141`) |

## Eenheden en vaste afspraken

- Alle tijden in minuten: `dag_min`, `duur_min`, `contract_min` (per week), `verlofrecht_min` (per jaar) (`migraties/1550-verlof.sql:10-17`). Het scherm toont `u:mm` (`urenapp/urenapp.js:1513`) en de HR-velden in uren (`portaal/portaal.js:2666-2669`).
- Datums als `jjjj-mm-dd` (`verlof/routes.mjs:29`, `verlof/routes.mjs:135`); "vandaag" in Europe/Amsterdam (`verlof/routes.mjs:144`).
- `dag_min` wordt bij het aanvragen vastgelegd, zodat een latere wijziging van het contract de geschiedenis niet verschuift (`migraties/1550-verlof.sql:15-16`, `verlof/routes.mjs:107`).
- Overwerk: `van` is de maandag van de week (`migraties/1550-verlof.sql:37`).
- Geen DELETE: weg is de stand `ingetrokken` of `afgewezen` (`migraties/1550-verlof.sql:60`).
- In de audit alleen de soort of de stand (`verlof/routes.mjs:215`, `verlof/routes.mjs:237`).
