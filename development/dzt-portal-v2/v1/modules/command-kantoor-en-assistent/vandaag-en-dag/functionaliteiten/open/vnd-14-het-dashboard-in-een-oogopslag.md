# VND-14 Het dashboard in één oogopslag

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een korte versie van Open voor Claude: de top tien als regels (wat, wie, wanneer, waarom, bron) en de rest als tellers per stapel. Voor een collega dezelfde vorm uit zijn eigen Mijn werk.
- **Stand in v1:** aan, regel zonder AI, alleen lezen (`vandaag/dashboard.mjs:1-8`).
- **Wie:** de eigenaar voor de versie uit Open; elke gebruiker met de groep werk in de Team-MCP voor de versie uit Mijn werk (`urenmcp/mcp.mjs:1116-1124`).
- **Schermen:** geen scherm; de MCP-tool `dashboard_lezen` (`mcp-tools.mjs:112-120`, `urenmcp/mcp.mjs:1121-1124`).
- **Routes, functie of taak:** `dashboard` (`vandaag/dashboard.mjs:15`) op `GET /api/open`; `werkDashboard` (`vandaag/dashboard.mjs:52`) op `GET /api/mijnwerk`.
- **Regels:**
  - Volgorde: te laat, vandaag, iemand wacht, geld, urgent, de rest; daarbinnen prio en de volgorde van Open (`vandaag/dashboard.mjs:26-32`).
  - Ter info, Je wacht op, Uren en facturen en stille tickets die niet over datum zijn: alleen tellers (`vandaag/dashboard.mjs:10`, `vandaag/dashboard.mjs:24`). Mail waarop iemand langer dan 10 werkdagen wacht of die oud is: de stapel oude mail (`vandaag/dashboard.mjs:9`, `vandaag/dashboard.mjs:25`).
  - Privé valt weg (`vandaag/dashboard.mjs:21`); ook de volgende afspraak als hij privé is (`mcp-tools.mjs:119`).
  - Voor een collega: te laat, deadline vandaag, een collega wacht, urgent, de rest; een ticket op Wacht is alleen een teller (`vandaag/dashboard.mjs:52-73`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:214`, `vandaag/toets.mjs:238`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dashboard`, `werkDashboard` | `vandaag/dashboard.mjs:15`, `vandaag/dashboard.mjs:52` |
