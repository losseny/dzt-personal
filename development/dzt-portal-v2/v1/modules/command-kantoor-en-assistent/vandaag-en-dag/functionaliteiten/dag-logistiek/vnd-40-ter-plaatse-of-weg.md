# VND-40 Ter plaatse of weg

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de app vraagt of de eigenaar nog bij de afspraak van net is. Zo blijft het moment op afronden tot hij echt weg is.
- **Stand in v1:** aan (`dag/routes.mjs:1019-1041`).
- **Wie:** alleen de eigenaar, met locatietoestemming op het toestel (`dag/routes.mjs:1021`).
- **Schermen:** het startscherm (`app.js:7083`, `app.js:7115`).
- **Routes, functie of taak:** `POST /api/afstand { lat, lng }` (`dag/routes.mjs:1026`); `standBij` (`dag/kern.mjs:242`).
- **Regels:**
  - Vergelijkt met het punt dat de route al gaf; anders één Routes-vraag per afspraak naar de plek uit `/api/dag` (`dag/routes.mjs:1033-1039`).
  - Antwoord alleen `ter_plaatse`, `weg` of `onbekend` (`dag/routes.mjs:1023-1024`, `dag/routes.mjs:1040`).
  - De app vraagt hooguit elke 2 minuten (`dag/routes.mjs:1021`).
  - Geen bon en geen audit (`server.mjs:1116`).
- **Gegevens:** geen.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/afstand`, `plekPunt`, `plekTekst` | `dag/routes.mjs:1026`, `dag/routes.mjs:359` |
