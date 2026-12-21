# VRL-08 Aanvragen goedkeuren of afwijzen

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet alle open aanvragen van iedereen met naam, wat het is, de notitie, wat de aanvrager nog over heeft en zijn saldo. Hij keurt elke aanvraag goed of wijst hem af.
- **Stand in v1:** flag `verlof` (true) (`migraties/1550-verlof.sql:54`).
- **Wie:** alleen de eigenaar (`verlof/routes.mjs:230`); een andere admin of de medewerker zelf krijgt 404.
- **Schermen:** Uren-app › Verlof, blok "Te beoordelen" met de knoppen Goedkeuren en Afwijzen; Afwijzen vraagt bevestiging, Goedkeuren niet (`urenapp/urenapp.js:1585-1589`, `urenapp/urenapp.js:1542`). Zonder open aanvragen "Niets te beoordelen." (`urenapp/urenapp.js:1589`). Staat `verlof.team` uit, dan de tekst dat het alleen voor de eigenaar aan staat (`urenapp/urenapp.js:1585`).
- **Routes, functie of taak:** lezen: `GET /api/verlof`, het veld `open` voor de eigenaar (`verlof/routes.mjs:184-192`). Beslissen: `POST /api/verlof/:id` met `actie` `goedkeuren` of `afwijzen` en `row_version` (`verlof/routes.mjs:220-240`).
- **Regels:** `open` = alle rijen met stand `aangevraagd`, op `van` gesorteerd, met `over` en `saldo` uit het jaaroverzicht van de aanvrager (`verlof/routes.mjs:186`, `verlof/routes.mjs:191-192`). Beslissen: dezelfde controles op `row_version` en stand als bij intrekken (`verlof/routes.mjs:224-228`). Bij goedkeuren van vrije uren van het saldo wordt het saldo zonder deze aanvraag opnieuw gekeurd; te weinig geeft 409 (`verlof/routes.mjs:231-234`). Er is geen controle op het resterende verlofrecht bij goedkeuren `[gecontroleerd]` (`verlof/routes.mjs:220-240`). De stand wordt `goedgekeurd` of `afgewezen` met `beslist_op = now()` (`verlof/routes.mjs:235-236`). Audit `verlof.goedkeuren` of `verlof.afwijzen` met de stand (`verlof/routes.mjs:237`). Belletje naar de aanvrager als die niet de eigenaar zelf is (`verlof/routes.mjs:238`, VRL-11). Een beslissing is een eindstand: geen route om hem terug te draaien `[gecontroleerd]` (`verlof/routes.mjs:228`).
- **Gegevens:** leest `verlof`, `gebruiker`, `hr_medewerker`; schrijft `verlof`, `audit_event`, `inbox`.
- **Toets:** `verlof/toets.mjs:117-129` (alleen de eigenaar, `row_version`, al beslist, belletje met de uitkomst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/verlof/:id'`, saldocontrole | `verlof/routes.mjs:220`, `verlof/routes.mjs:231` |
| `open` in `'GET /api/verlof'` | `verlof/routes.mjs:186` |
| Blok Te beoordelen, `vActie` | `urenapp/urenapp.js:1585`, `urenapp/urenapp.js:1541` |
