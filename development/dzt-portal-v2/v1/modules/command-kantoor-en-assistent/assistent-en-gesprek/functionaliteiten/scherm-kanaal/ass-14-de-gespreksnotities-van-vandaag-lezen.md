# ASS-14 De gespreksnotities van vandaag lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de notities die vandaag uit het gesprek zijn vastgelegd, nieuwste eerst, met onderwerp, besluiten, vervolg en tijd.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, ook via het agent-account (`scherm/routes.mjs:146`, `server.mjs:380`); alleen de eigen notities (`scherm/routes.mjs:147`).
- **Schermen:** Command `#scherm?blok=gesprek` (`app.js:4069-4076`).
- **Routes, functie of taak:** `GET /api/gespreknotities` (`scherm/routes.mjs:145-150`).
- **Regels:** vanaf het begin van de dag in Amsterdamse tijd; hooguit 50 (`scherm/routes.mjs:147-148`).
- **Gegevens:** leest `gespreknotitie`.
- **Toets:** geen aparte toets gevonden voor het lezen; `scherm/toets.mjs:150` dekt het schrijven.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/gespreknotities'` | `scherm/routes.mjs:145` |
| De kaart `gesprek` | `app.js:4069` |
