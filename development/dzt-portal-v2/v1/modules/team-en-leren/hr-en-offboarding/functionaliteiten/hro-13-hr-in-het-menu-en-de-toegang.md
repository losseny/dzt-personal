# HRO-13 HR in het menu en de toegang

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** HR staat in het portaalmenu onder Bedrijf, alleen voor de eigenaar. Elke laag laat alleen de eigenaar door: het menu, de router van het portaal, het slot van het portaaladres, de lijst van de agent en de poort in de route.
- **Stand in v1:** aan; geen vlag.
- **Wie:** alleen de eigenaar.
- **Schermen:** menu `/#hr` (`dzt-schil.js:687`); router `portaal/portaal.js:2795`, `portaal/portaal.js:2798`.
- **Routes, functie of taak:** de poort `alleenEigenaar` in elke HR-route (`hr/routes.mjs:30`).
- **Regels:**
  - Menu en router tonen HR alleen met `ik.command` (`dzt-schil.js:687`, `portaal/portaal.js:2795`, `portaal/portaal.js:2798`); `/api/ik` zet `command` alleen voor de eigenaar zonder agent (`server.mjs:669`).
  - De poort: recht `cc.eigenaar` en het e-mailadres van `EIGENAAR`, geen agent; anders 404 `onbekend` (`hr/routes.mjs:30`, `fit/routes.mjs:17`, `server.mjs:316`; e-mailadres niet overgenomen).
  - Op het portaaladres staan de HR-routes in `PORTAAL_EIGENAAR_ROUTES`, niet in de lijst voor iedereen (`server.mjs:304`, `server.mjs:309`).
  - De agent nooit: `hr` en `hritem` staan in `AGENT_NOOIT` (`server.mjs:392-393`).
  - Geen bon in `command_receipt` voor `/api/hr` en `/api/hritem` (`server.mjs:1137`).
  - Niet op het toestel: de paden die het portaal mag bewaren noemen `/api/hr` niet (`portaal/portaal.js:12`; commentaar `portaal/portaal.js:2520-2521`).
  - Met het tweede slot dicht vervalt het e-mailadres van de eigenaar en elk recht dat met `hr.` begint (`eigenaarslot/slot.mjs:32`, `eigenaarslot/slot.mjs:43`).
- **Gegevens:** geen eigen.
- **Toets:** `hr/toets.mjs:92-96`, `eigenaarslot/toets.mjs:120-124`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `alleenEigenaar`, `isFitEigenaar`, `PORTAAL_EIGENAAR_ROUTES`, `AGENT_NOOIT` | `hr/routes.mjs:30`, `fit/routes.mjs:17`, `server.mjs:304`, `server.mjs:392` |
