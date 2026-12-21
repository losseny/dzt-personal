# Orders en PO: achtergrondtaken

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `po` | regel | `10 * 60e3` | De PO-ronde: hooguit drie PO-mails per ronde lezen, koppelen, de quote zoeken en (bij beleid `aan`) voorstel, bestelling en todo maken (ORD-20 tot en met ORD-26). Log alleen bij een andere stand dan `uit` of `niets`, met codes | `server.mjs:1955-1961`, `po/po.mjs:227-265` |

Geen eigen taak, wel aangeroepen vanuit een taak of route van een andere module:

| Aanroep | Waarvandaan | Vindplaats |
|---|---|---|
| `bijBevestiging` (ORD-18) | de actieronde van de mail (module Mail) | `mail/acties.mjs:337-342` |
| `bijBestelling` (ORD-17) | de route Zet in Gmail (module Mail), geen taak | `mail/routes.mjs:873` |
| `maakInkooptaken` (ORD-15) | de statuswissel naar akkoord (module Offertes), geen taak | `sales.mjs:340-343` |
| `leesOrdersVoorRegels` (ORD-13) | de taak `regels`, `15 * 60e3` (module Regels en ketens) | `server.mjs:2287-2288` |
| `isDigitaal`, `SLEUTEL` en `MAX_PER_DAG` | de taak `licentie` (module Project-uitvoering) zet een licentieregel op binnen onder dezelfde beleidssleutel `orders.inkoopstatus`; trigger `licentie` in `order_inkoop_actie` | `server.mjs:2373-2374`, `licentie/licentie.mjs:25`, `migraties/1331-project-auto.sql:62-66` |

De taak `po` loopt via het register `elke` (`server.mjs:1742-1743`).
