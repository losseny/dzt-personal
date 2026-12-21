# KNS-30 De lezer van de kansen voor andere modules

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kansen in de vorm die Opvolgen, het bord, de klantprofielen, Financiën en Acquisitie eerder uit Notion kregen, nu uit de database. Geen route.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** geen eigen controle: de aanroeper bepaalt wie het krijgt.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `leesKansen` en `alsDeal` (`salesdb/kansen.mjs:111-127`); `pipeline()` in `maakOpvolgRoutes` (`opvolgen/routes.mjs:37`). Doorgegeven aan Financiën, DZT Sales en Acquisitie (`server.mjs:592`, `server.mjs:993`, `server.mjs:1000`, `server.mjs:1006`); `leesKansen` direct in de module Klanten (`klanten/routes.mjs:31`, `klanten/routes.mjs:62`).
- **Regels:** het id is het interne id als tekst, de link wijst naar `/salesapp#kans/<id>` (`salesdb/kansen.mjs:114`). `klantNotion` blijft voor de klantprofielen (`salesdb/kansen.mjs:116`). `contacten` is altijd leeg (`salesdb/kansen.mjs:118`). Een fout bij het lezen geeft null ("niet gelezen") en een code in het log (`opvolgen/routes.mjs:24`, `opvolgen/routes.mjs:37`).
- **Gegevens:** leest `deal` met `klant`, `project`, `gebruiker`, `deal_actie`, `externe_ref`.
- **Toets:** `salesdb/toets-kansen.mjs:152` (E: zonder Notion).
- **Zekerheid:** `[gecontroleerd]`. Hoe Financiën en Klanten de lezing gebruiken is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesKansen`, `alsDeal`, `pipeline` | `salesdb/kansen.mjs:127`, `salesdb/kansen.mjs:111`, `opvolgen/routes.mjs:37` |
