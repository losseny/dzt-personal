# ASS-18 Uren via de lokale koppeling

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de actieve klanten, projecten, taken en medewerkers, leest geschreven uren en totalen. Hij schrijft één nieuwe urenregel. Wijzigen en wissen kan niet via de koppeling.
- **Stand in v1:** aan in de lokale koppeling (ASS-15); niet op afstand. `[gecontroleerd]`.
- **Wie:** de eigenaar (lokaal); de rechten van de urenroutes gelden (`mcp.mjs:2-3`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `uren_projecten` (`mcp.mjs:53-67`, `GET /api/lijsten`), `uren_lezen` (`mcp.mjs:69-75`, `GET /api/uren`), `uren_overzicht` (`mcp.mjs:77-80`, `GET /api/rapport`), `uren_schrijven` (`mcp.mjs:82-95`, `POST /api/uren`).
- **Regels:**
  - Een medewerker wordt opgegeven als e-mailadres en vertaald via `/api/lijsten`; geen account geeft een fout (`mcp.mjs:42-47`). Zonder medewerker: de eigenaar; bij lezen kan ook `alle` (`mcp.mjs:70-74`).
  - Schrijven: hele minuten 1 tot 1440, notitie tot 2000 tekens, kwalificatie optioneel, een `opdracht_id` als vaste sleutel zodat herhalen geen tweede regel geeft; optioneel `taak` (een projecttaak of ticket) als `koppel` (`mcp.mjs:86-95`).
  - `uren_projecten` geeft ook de Harvest-id's van projecten en taken mee (`mcp.mjs:61-64`).
  - De keuringen van een uur (week open, maximum per dag) staan in de module Uren; zie [koppelingen](../../koppelingen.md).
- **Gegevens:** via de urenroutes.
- **Toets:** geen toets gevonden die deze tools aanroept.
- **Zekerheid:** `[gecontroleerd]` voor de tools; het gedrag van de routes hoort bij Uren.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uren_projecten`, `uren_lezen`, `uren_overzicht`, `uren_schrijven` | `mcp.mjs:53`, `mcp.mjs:69`, `mcp.mjs:77`, `mcp.mjs:82` |
