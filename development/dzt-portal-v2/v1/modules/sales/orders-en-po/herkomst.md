# Orders en PO: herkomst

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 28 oktober 2026 | `[onbekend]` | regel | Versturen van de bestelling blijft de knop van de eigenaar ("harde grens 28 okt") | `po/po.mjs:13-14` |
| 29 oktober 2026 | Dennie | gevraagd | *"Kan ik dit allemaal nu in het project kaart dashboard zien?"* (inkoop): het ontstaan van `klanten/inkoop.mjs`. Ook in de [herkomst van Klanten](../../klanten/klanten/herkomst.md), voor het blok op het profiel | `klanten/inkoop.mjs:2`; `CLAUDE.md` regels 1028-1034 |
| 4 november 2026 | Dennie | besluit | *"Ja, bouw dat"*: de inkoop uit `werkitem` na de overstap (`leesInkoopWerk`). Verhuisd uit de [herkomst van Klanten](../../klanten/klanten/herkomst.md) op 21 december 2026 | `klanten/inkoop.mjs:111-112` |
| 6 november 2026 | Dennie | gevraagd | *"kan je zorgen dat je die prodcedure wel grotendeels if this than that maakt buiten AI om?"* en op het advies *"Volgens advies"*: PO binnen als regel | `po/po.mjs:1-3`; `migraties/1136-po.sql:1-2` |
| 11 november 2026 | `[onbekend]` | besluit | Het orderoverzicht: een order is een offerte met akkoord of PO, geen ordertabel, alles afgeleid; alleen de eigenaar | `orders/orders.mjs:2-8`; `migraties/1156-orders.sql:1-3` |
| 11 november 2026 | Dennie | gevraagd | *"automatisch updaten als we het bestellen en ook detecteren als er een blockade is"*, daarna *"Ja, bouw beide"*: de automatische inkoopstatus en de signalen | `orders/inkoopstatus.mjs:2`; `migraties/1157-orders-inkoopstatus.sql:1-2`; `orders/orders.mjs:13` |
| 11 november 2026 | Dennie | gezegd | *"Aanvraag - Offerte - akkoord - PO - Inkopen - Leveren - Factureren - Nazorg. dus de hele keten moet helder"*: de keten van acht stappen | `orders/orders.mjs:16-17`; `orders/scherm.js:5` |
| 11 november 2026 | Dennie | gezegd | *"zet die in mijn portal ... net als sales"*: één scherm in Command en op het portaal | `orders/scherm.js:6` |
| 11 november 2026 | `[onbekend]` | besluit | De MCP-tools `orders_lezen` en `order_po_koppelen` | `orders/orders.mjs:8`; `CLAUDE.md:1713` (DZT Mail) |
| 11 november 2026 | `[onbekend]` | besluit | Een geïmporteerde Harvest-estimate krijgt de PO die de automaat aan die estimate hing | `migraties/1158-offerte-harvest-estimate.sql:1-3` |
| 11 november 2026 | `[onbekend]` | waarneming | Review: geen PO maar alles gefactureerd en betaald blijft niet op PO hangen; alleen facturen van dezelfde Harvest-klant | `orders/toets.mjs:165`, `orders/toets.mjs:190` |
| 12 november 2026 | `[onbekend]` | besluit | Inkooptaken vanzelf bij akkoord en de knop Maak inkooptaken | `orders/inkooptaken.mjs:1-6`; `CLAUDE.md:415` (Offerte-import) |
| 12 november 2026 | `[onbekend]` | besluit | De leeftijd van een signaal in werkdagen; een order die vastzit komt op Vandaag via DZT Regels | `orders/orders.mjs:79-80`; `CLAUDE.md:416` |
| 12 november 2026 | `[onbekend]` | besluit | Sales op het portaal alleen voor de eigenaar; Orders heeft geen eigen pagina meer | `CLAUDE.md:1731-1750` |
| 13 november 2026 | `[onbekend]` | waarneming | Sales vandaag: een conceptfactuur in Command en een in Harvest op dezelfde order; het signaal `factuur_twee_bronnen` | `orders/orders.mjs:119-120` |
| 14 november 2026 | `[onbekend]` | waarneming | Review: een termijnfactuur is niet de hele order | `orders/orders.mjs:65`; `orders/toets.mjs:25` |
| 20 november 2026 | Dennie | gezegd | *"Licenties onderweg (digitaal) en komen in de mailbox als order bevestigingen"*; gekozen: vanzelf via de mail. Een digitale regel gaat bij een orderbevestiging naar binnen | `orders/inkoopstatus.mjs:45-46`; `migraties/1261-ontvangst-digitaal.sql:1-3` |
| 24 november 2026 | `[onbekend]` | regel | Het aantal van een offerteregel is vrije tekst; alleen een heel getal telt | `po/po.mjs:126` |
| 25 november 2026 | `[onbekend]` | besluit | Geld alleen voor de eigenaar; daarom geen bedragen op een inkooporder | `inkooporder/inkooporder.mjs:8` |
| 28 november 2026 | Dennie | besluit | *"Jup"* op "een concept in het portaal": de PO-regel maakt een factuur in het portaal in plaats van in Harvest | `po/po.mjs:163-164`; `po/po.mjs:9-10` |
| 3 december 2026 | Dennie | besluit | Na de melding dat concepten uit PO's geannuleerd tussen de te verzenden facturen stonden (klantnaam niet overgenomen): *"ga verder met punt 4"*. De factuur uit een PO komt pas na zijn Ja | `migraties/1338-po-factuurvoorstel.sql:1-3`; `po/po.mjs:297`; `CLAUDE.md:317-320` (Facturen) |
| 4 december 2026 | Dennie | gezegd | *"die orders lijst is ook nog zo onoverzichtelijk als wat, misschien kan je kijken hoe je dat bij facturen hebt gedaan"*: tabs en één rustige tabel | `orders/scherm.js:14-15` |
| 11 december 2026 | Dennie | besluit | *"Ja, volgens advies en ook via mcp"*: inkooporders aan een leverancier door het team. Aanleiding: een PO aan een leverancier kon niet (naam niet overgenomen) | `inkooporder/inkooporder.mjs:2-3`; `migraties/1410-inkooporder.sql:1-4`; `CLAUDE.md:3629-3647` |
| 15 december 2026 | Dennie | gevraagd | Een herinnering als een offerte geen PO krijgt: de signalen `offerte_zonder_po` en `offerte_verlopen` | `orders/orders.mjs:35`, `orders/orders.mjs:86-87`; `CLAUDE.md:3797-3799`, `CLAUDE.md:3821-3823` |
| 15 december 2026 | `[onbekend]` | regel | De kleur van een signaal naar de dagen sinds de laatste beweging | `orders/scherm.js:134` |
| 18 december 2026 | Dennie | besluit | *"1"* (K4 B, migratie 1530): orders lezen en een PO zetten niet meer via de koppeling op afstand; alleen de lokale MCP | `server.mjs:386-387`; `mcp-tools.mjs:336-337` |
