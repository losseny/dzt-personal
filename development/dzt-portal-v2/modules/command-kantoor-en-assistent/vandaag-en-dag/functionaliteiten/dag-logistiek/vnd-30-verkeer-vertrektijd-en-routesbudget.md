# VND-30 Verkeer, vertrektijd en het budget voor Google Routes

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de reistijd met verkeer naar de eerste afspraak met een plek, de vertrektijd en "vertrek uiterlijk", met wat er mee moet. Alle vragen aan Google Routes delen één dagbudget; Instellingen toont hoeveel er vandaag gebruikt is.
- **Stand in v1:** aan (`dag/routes.mjs:231-255`, `dag/routes.mjs:1107-1120`, `dag/routes.mjs:962-966`).
- **Wie:** alleen de eigenaar.
- **Schermen:** het startscherm, Je dag, de autostand (via `GET /api/dag`); Instellingen Persoonlijk (`app.js:3153`).
- **Routes, functie of taak:** `GET /api/dag`, veld `verkeer` (`dag/routes.mjs:1141`); `GET /api/routesteller` (`dag/routes.mjs:963`); `verkeer` en `routeMeting` (`dag/routes.mjs:233-255`); `eersteMetPlek`, `vertrekUit`, `meeTeNemen` (`dag/kern.mjs:155`, `dag/kern.mjs:167`, `dag/kern.mjs:264`).
- **Regels:**
  - `MAX_VERKEER_PER_DAG` = 200; `/api/dag` stopt 10 eerder (`RESERVE_VERTREK`) voor de vertrekmelding (`dag/routes.mjs:58-60`, `dag/routes.mjs:242`). Op = fout `verkeer_budget_op` (`dag/routes.mjs:236`). De teller staat in het geheugen en begint elke dag op 0 (`dag/routes.mjs:231-237`).
  - Vanaf de afspraak ervoor (hooguit 4 uur) of het vertrekadres; een reisblok in de agenda gaat voor (`dag/routes.mjs:12-13`, `dag/kern.mjs:15`, `dag/routes.mjs:243-249`).
  - Vertrek = begin − reistijd − 10 minuten; uiterlijk = begin − reistijd − 15 minuten, naar beneden op 5 minuten (`dag/kern.mjs:15`, `dag/kern.mjs:163-167`).
  - Bewaartijd 10 minuten; voor een afspraak die meer dan twee uur weg is 30 minuten (`dag/routes.mjs:52-55`, `dag/routes.mjs:243`).
  - Navigeer en Neem mee alleen vóór 18:00 en nooit vanaf het vertrekadres als bestemming (`dag/routes.mjs:338-340`, `dag/routes.mjs:1113-1120`).
  - De routesteller geeft alleen het getal (`dag/routes.mjs:962-966`); `NIET_LOKAAL` (`app.js:7043`).
  - Het laatste vertrek blijft in het geheugen voor het moment onderweg en voor Chief (`dag/routes.mjs:350-352`, `dag/routes.mjs:1136-1137`).
- **Gegevens:** de vertrekadres-route `GET /api/mijnvertrekadres` (module ritten); geen tabel.
- **Toets:** `dag/toets.mjs:55`, `dag/toets.mjs:89`, `dag/toets.mjs:234`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MAX_VERKEER_PER_DAG`, `RESERVE_VERTREK`, `routeMeting`, `verkeer` | `dag/routes.mjs:58-60`, `dag/routes.mjs:231-255` |
| `agendaLijst`, `eersteMetPlek`, `vertrekUit`, `VERTREK` | `dag/kern.mjs:137-183` |
