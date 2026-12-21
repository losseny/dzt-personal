# Orders en PO: verschillen tussen documentatie en code

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:1713` (DZT Mail): `orders_lezen` en `order_po_koppelen` staan in `mcp-tools.mjs` en worden gebruikt door `mcp.mjs` en `mcp-http.mjs` | Sinds 18 december 2026 alleen in de lokale stdio-MCP met `sales: true` (`mcp-tools.mjs:57`, `mcp-tools.mjs:336-339`, `mcp.mjs:274`); `AGENT_ROUTES` kent de routes niet meer (`server.mjs:386-387`) |
| Commentaar `orders/orders.mjs:8-9`: de koppeling (agent) mag namens de eigenaar lezen en een PO zetten | `poort` laat het agent-account nog door bij lezen en een PO (`orders/orders.mjs:264`, `orders/orders.mjs:276`, `orders/orders.mjs:352`), maar de server laat het niet bij de route komen (`server.mjs:380-388`); de toets verwacht 404 (`orders/toets.mjs:414-416`, `orders/toets.mjs:476`) |
| Commentaar `orders/orders.mjs:18-19`, `orders/orders.mjs:46` en `orders/orders.mjs:128-131`: de Harvest-facturen komen uit de gecachete lezer van de server, tot 1 januari 2027; zonder lezer na die datum | De server geeft sinds 28 november 2026 `harvestUitArchief` mee: het eigen archief `harvest_factuur`, niet live (`server.mjs:1753-1757`, `harvest.mjs:211-219`). Een leeg archief geeft een fout en dus "niet gelezen" (`harvest.mjs:217`, `orders/orders.mjs:288`) |
| `migraties/1136-po.sql:3`: de PO-regel maakt de factuur als concept in Harvest | Sinds 3 december 2026 een factuurvoorstel in `po_order.voorstel`; het concept in het portaal komt pas na Ja (`po/po.mjs:297-326`, `migraties/1338-po-factuurvoorstel.sql:1-4`). `factuurVoorstel` (de vorm voor Harvest) wordt alleen nog gebruikt als bron voor `portaalFactuur` (`po/po.mjs:168`) |
| `docs/handboek/moduleoverzicht.md:78`: po maakt een "concept-factuur" | Een factuurvoorstel, geen concept (`po/po.mjs:9-11`, `po/po.mjs:325`) |
| `CLAUDE.md:3647`: `GET /api/inkooporders/:project`, `GET\|POST /api/inkoopordertaak/:stap` | De parameter heet in de code `:id` (`inkooporder/inkooporder.mjs:129`, `inkooporder/inkooporder.mjs:137`, `inkooporder/inkooporder.mjs:147`); de betekenis is gelijk |
| Commentaar `orders/scherm.js:3`: het scherm leest; PO koppelen, Kies project en + Taak zijn de klikken | Het scherm heeft ook de knoppen Maak inkooptaken en Ongedaan, die schrijven (`orders/scherm.js:96-102`, `orders/scherm.js:124-128`) |
| Commentaar `orders/inkoopstatus.mjs:7-8` en `migraties/1157-orders-inkoopstatus.sql:11`: naar 3 of 4 | Een digitale regel gaat bij een bevestiging naar 5 (`orders/inkoopstatus.mjs:74-78`), sinds `migraties/1261-ontvangst-digitaal.sql:4-5`; ook de kop van het bestand noemt dat (`orders/inkoopstatus.mjs:13`) |
| `CLAUDE.md:416`: een signaal dat al drie werkdagen staat komt op Open | Het aantal werkdagen is een veld van de regel `order_blokkade` (1 tot 30) (`regels/kern.mjs:129`); de waarde in productie is `[onbekend]` |

Niet als verschil gevonden in de gelezen secties: de inkooporders (`CLAUDE.md:3629-3647`) en de inkooptaken (`CLAUDE.md:415`) komen op de gelezen punten overeen met de code. `root-CLAUDE.md` en `mail-toets.md`, waar `po/po.mjs:2` naar verwijst, staan buiten de repo en zijn niet gelezen.
