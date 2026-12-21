# ASS-24 De dag, Open en het dashboard lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest het dagplan van vandaag (moment en dag), wat er per groep openstaat en een kort dashboard met de volgende afspraak, een top en tellers per stapel.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`GET /api/moment`, `/api/dag`, `/api/open` staan in `AGENT_ROUTES`, `server.mjs:380`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `dag_lezen` (`mcp-tools.mjs:90-99`; `GET /api/moment`, `GET /api/dag`), `open_lezen` (`mcp-tools.mjs:101-109`; `GET /api/open`), `dashboard_lezen` (`mcp-tools.mjs:112-120`; `GET /api/open` en `dashboard` uit `vandaag/dashboard.mjs`).
- **Regels:**
  - `dag_lezen`: alleen vandaag; een andere datum geeft een fout (`mcp-tools.mjs:96`); een fout bij `/api/dag` komt als `fout` in het antwoord (`mcp-tools.mjs:97`).
  - `open_lezen`: rijen met `prive` vallen weg; de bronnen die niet gelezen zijn staan in `niet_gelezen` (`mcp-tools.mjs:106-108`).
  - `dashboard_lezen`: `top` 1 tot 25, standaard 10; een volgende afspraak die privé lijkt wordt `null` (`mcp-tools.mjs:116-119`).
- **Gegevens:** via de routes van Vandaag en dag.
- **Toets:** `scherm/toets.mjs:301` (guard, `dag_lezen` en `open_lezen`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dag_lezen`, `open_lezen`, `dashboard_lezen` | `mcp-tools.mjs:90`, `mcp-tools.mjs:101`, `mcp-tools.mjs:112` |
