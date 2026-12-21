# Module: Orders en PO

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module heeft drie delen. Het orderoverzicht (`orders/`) laat de eigenaar elke offerte met akkoord of met een PO van de klant zien als order, met een afgeleide status, een keten van acht stappen, signalen waar het hapert en de facturen; het staat op het portaal op `/sales#orders` en in Command als `#orders`. Daaromheen maakt het systeem inkooptaken bij akkoord en zet het de inkoopstatus vanzelf bij bestellen en bij een orderbevestiging. PO binnen (`po/`) is een achtergrondregel die PO-mails van een vaste afzender leest, aan een offerte koppelt en (als hij aan staat) een factuurvoorstel, een bestelvoorstel en een todo maakt. Inkooporders (`inkooporder/`) laten het team een PO aan een leverancier maken op een inkooptaak, zonder bedragen, met de PDF in Drive, op `/inkooporder`.

## Afbakening en bestanden

Erbij: het orderoverzicht en zijn scherm; PO koppelen en project koppelen; de inkooptaken bij akkoord en de knop; de automatische inkoopstatus en Ongedaan; de PO-ronde met PDF lezen, koppelen, quote, factuurvoorstel, bestelvoorstel en todo; inkooporders maken, lezen, intrekken en de PDF; de inkoopwerklijst per project in `klanten/inkoop.mjs`; de MCP-tools van orders en inkooporders.

Niet erbij (zie [koppelingen](koppelingen.md)): de offerte zelf en de statuswissel naar akkoord (module `offertes`); Ja en Nee op het factuurvoorstel en de facturen (module `facturen`); Zet in Gmail en de actieronde van de mail (modules `mail-kern` en `mail-weging-en-concepten`); de regel `order_blokkade` (module `regels-en-ketens`); Onderweg, Binnen, licenties en pakbonnen, die functies van deze module gebruiken (module `project-uitvoering`); projecttaken en + Taak (module `projecten`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `orders/orders.mjs` | De routes van het orderoverzicht, de afleiding van status, keten en signalen, de facturen, `leesOrdersVoorRegels` | 419 |
| `orders/inkoopstatus.mjs` | De automatische inkoopstatus bij bestellen en bevestigen | 130 |
| `orders/inkooptaken.mjs` | Inkooptaken bij akkoord | 113 |
| `orders/scherm.js` | Het scherm Orders (`window.dztOrders`), voor Command en `/sales` | 170 |
| `orders/toets.mjs` | Moduletoets | 1162 |
| `po/po.mjs` | De PO-ronde en haar delen | 351 |
| `po/pdftekst.py` | PDF naar tekst met PyMuPDF | 21 |
| `po/toets.mjs` | Toets van de PO-regel, puur | 129 |
| `po/toets-voorstel.mjs` | Toets van het factuurvoorstel tegen de database | 135 |
| `po/toets-bron.json` | Vaste invoer: echte PDF-tekst (namen niet overgenomen) | 4 |
| `inkooporder/inkooporder.mjs` | De routes van inkooporders, de PDF, Drive, `posPerProject` | 239 |
| `inkooporder/scherm.js` | Het scherm `/inkooporder` | 85 |
| `inkooporder/inkooporder.html` | De pagina `/inkooporder` | 29 |
| `inkooporder/toets.mjs` | Moduletoets | 159 |
| `klanten/inkoop.mjs` | De inkoopwerklijst per project uit Linear of `werkitem` (`inkoopRegel`, `orderTabel`), gelezen door de signalen (ORD-04) en de inkoopstatus (ORD-17); beschreven in ORD-04 | 134 |
| `server.mjs` | Import, routes, portaalsloten, agentlijst, statische paden, de taak `po`, de aanroep voor DZT Regels, de Harvest-lezer | 2411 (deel) |
| `app.js` | `#orders` in Command, menu, doorsturen naar het portaal | 10624 (deel) |
| `sales/sales.js` | `#orders` op `/sales` | 185 (deel) |
| `mcp-tools.mjs` | `orders_lezen`, `order_po_koppelen` | 708 (deel) |
| `urenmcp/mcp.mjs` | `po_maken`, `po_lezen` | 1555 (deel) |
| `sales.mjs` | De aanroep van `maakInkooptaken` bij akkoord | 1247 (deel) |
| `mail/routes.mjs` | De aanroep van `bijBestelling` | 896 (deel) |
| `mail/acties.mjs` | De aanroep van `bijBevestiging` | 354 (deel) |
| `migraties/1136-po.sql` | `po_order`, beleid `po`, voorstel `po` op `mail_drafts` | 37 |
| `migraties/1156-orders.sql` | `offerte.po_nummer`, `po_datum`, `po_thread` | 8 |
| `migraties/1157-orders-inkoopstatus.sql` | `order_inkoop_actie`, beleid `orders.inkoopstatus` | 29 |
| `migraties/1158-offerte-harvest-estimate.sql` | `offerte.harvest_estimate_id` | 4 |
| `migraties/1261-ontvangst-digitaal.sql` | `order_inkoop_actie.naar` mag 5 | 13 (deel) |
| `migraties/1331-project-auto.sql` | Trigger `licentie` en offerte leeg op `order_inkoop_actie` | 75 (deel) |
| `migraties/1338-po-factuurvoorstel.sql` | Het factuurvoorstel op `po_order` | 11 |
| `migraties/1410-inkooporder.sql` | `inkooporder` en de databaserechten | 34 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:140`, `server.mjs:159`, `server.mjs:173` (import); `server.mjs:941`, `server.mjs:970` (routes); `server.mjs:250-251`, `server.mjs:280`, `server.mjs:291` (portaal en Werk); `server.mjs:380-388` (agent); `server.mjs:1228`, `server.mjs:1238-1239` (statische paden `/inkooporder`, `/inkooporder.js`, `/orders.js`); `server.mjs:1955-1961` (taak `po`); `server.mjs:1757` (Harvest-lezer); `server.mjs:2287` (DZT Regels); `app.js:114-118`, `app.js:245`, `app.js:368`, `app.js:539`, `app.js:2526-2528`; `sales/sales.js:86-87`, `sales/sales.js:148`, `sales/sales.js:155`; `dzt-schil.js:673`; `sw.js:12`; `werk/scherm.js:2210`, `werk/scherm.js:4257`.

Gelezen, helemaal: `orders/orders.mjs`, `orders/inkoopstatus.mjs`, `orders/inkooptaken.mjs`, `orders/scherm.js`, `po/po.mjs`, `po/pdftekst.py`, `inkooporder/inkooporder.mjs`, `inkooporder/scherm.js`, `inkooporder/inkooporder.html`, de migraties 1136, 1156, 1157, 1158, 1338 en 1410.

Gelezen, deels: `server.mjs` (250-251, 276-300, 309, 316, 378-393, 925-945, 970, 1228-1239, 1742-1757, 1950-1980, 2280-2290, 2368-2380); `app.js` (110-145, 238-245, 368, 384-395, 536-540, 2526-2528, 3124); `sales/sales.js` (86-87, 148, 155); `dzt-schil.js` (665-675); `mcp-tools.mjs` (57, 320-380); `urenmcp/mcp.mjs` (885-911, 1214-1236); `sales.mjs` (30-31, 335-345); `mail/routes.mjs` (23, 860-880); `mail/acties.mjs` (330-345); `regels/kern.mjs` (123-140); `facturen.mjs` (443-476, alleen de regels met `povoorstel` en `po_order`); `harvest.mjs` (205-220); `volgende/volgende.mjs` (36-45); `salesapp/salesapp.js` (340-350); `portaal/portaal.js` (125-135); de migraties 1261 (1-10), 1331 (58-70), 1020 (135), 1151 (6-9), 1099 (11-13); `CLAUDE.md` (275, 314-322, 405-418, 1711-1716, 1729-1752, 3629-3650, 3797-3830); `docs/handboek/moduleoverzicht.md` (78); de toetsbestanden (de kopregels van de blokken).

Gelezen, helemaal op 21 december 2026: `klanten/inkoop.mjs` (beschreven in ORD-04).

Niet gelezen: `werk/kern.mjs`, `werk/spiegel.mjs` buiten regel 19, `kantoor/leveranciers.mjs`, `mail/notion-todo.mjs`, `mail/concepten.mjs`, `docmap/docmap.mjs`, `werk/projectdoc-rapport.mjs`, `factuur_pdf.mjs`, `licentie/licentie.mjs` en `ontvangst/ontvangst.mjs` buiten hun imports (andere modules; alleen de aanroep gelezen); `root-CLAUDE.md` en `mail-toets.md` (buiten de repo).

## Wie mag wat

Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`) | Het orderoverzicht lezen, PO en project koppelen, Maak inkooptaken, Ongedaan; iedereen anders 404 | `orders/orders.mjs:264`, `server.mjs:316` (adres niet overgenomen) |
| De eigenaar op het portaal | Alleen hij: `/orders.js` en de routes van orders staan in de lijsten van de eigenaar | `server.mjs:280`, `server.mjs:291`, `server.mjs:309` |
| Het agent-account (koppeling op afstand) | Niets van orders: niet in `AGENT_ROUTES`. De functie `poort` zou lezen en een PO zetten toelaten | `server.mjs:380-388`, `orders/orders.mjs:264`, `orders/orders.mjs:357` |
| De lokale stdio-MCP (als de eigenaar) | `orders_lezen`, `order_po_koppelen` | `mcp-tools.mjs:57`, `mcp.mjs:274` |
| Wie een offerte op akkoord zet | Maakt daarmee de inkooptaken (geen eigen recht) | `sales.mjs:340-343` |
| `werk.gebruiken` (admin, manager, medewerker, techlead), niet stagiair, partner, klant of agent, met de flag `werk` | Inkooporders lezen, maken, intrekken en de PDF; ook op het portaal en de host van Werk | `inkooporder/inkooporder.mjs:119`, `server.mjs:250-251`; rollen: [inventaris/rechten.md](../../../inventaris/rechten.md) regel 51 |
| `werk.gebruiken`, niet stagiair, in de teamkoppeling | `po_maken`, `po_lezen` | `urenmcp/mcp.mjs:891-892`, `urenmcp/mcp.mjs:904-905` |
| Geen gebruiker | De PO-ronde en de automatische inkoopstatus draaien als systeem; de audit van de inkoopstatus is zonder actor | `server.mjs:1956`, `orders/inkoopstatus.mjs:103` |

## Functionaliteiten

32 functionaliteiten, in vier groepen in `functionaliteiten/`: `overzicht/` (ORD-01 tot en met ORD-14), `inkoop-bij-orders/` (ORD-15 tot en met ORD-19), `po-binnen/` (ORD-20 tot en met ORD-26) en `inkooporders/` (ORD-27 tot en met ORD-32).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ORD-01 | Het orderoverzicht lezen | aan | [ord-01-het-orderoverzicht-lezen.md](functionaliteiten/overzicht/ord-01-het-orderoverzicht-lezen.md) |
| ORD-02 | De afgeleide orderstatus | aan | [ord-02-de-afgeleide-orderstatus.md](functionaliteiten/overzicht/ord-02-de-afgeleide-orderstatus.md) |
| ORD-03 | De keten van acht stappen | aan | [ord-03-de-keten-van-acht-stappen.md](functionaliteiten/overzicht/ord-03-de-keten-van-acht-stappen.md) |
| ORD-04 | Signalen: Let op | aan | [ord-04-signalen-let-op.md](functionaliteiten/overzicht/ord-04-signalen-let-op.md) |
| ORD-05 | Lopende offertes in het overzicht | aan | [ord-05-lopende-offertes-in-het-overzicht.md](functionaliteiten/overzicht/ord-05-lopende-offertes-in-het-overzicht.md) |
| ORD-06 | Facturen bij een order: DZT en Harvest | aan; Harvest uit het archief | [ord-06-facturen-bij-een-order.md](functionaliteiten/overzicht/ord-06-facturen-bij-een-order.md) |
| ORD-07 | PO zonder order | aan | [ord-07-po-zonder-order.md](functionaliteiten/overzicht/ord-07-po-zonder-order.md) |
| ORD-08 | Eén offerte lezen voor de PO-koppeling | aan | [ord-08-een-offerte-lezen-voor-de-po-koppeling.md](functionaliteiten/overzicht/ord-08-een-offerte-lezen-voor-de-po-koppeling.md) |
| ORD-09 | Een PO met de hand koppelen, wijzigen of weghalen | aan | [ord-09-een-po-met-de-hand-koppelen-of-weghalen.md](functionaliteiten/overzicht/ord-09-een-po-met-de-hand-koppelen-of-weghalen.md) |
| ORD-10 | Een project aan een order koppelen | aan | [ord-10-een-project-aan-een-order-koppelen.md](functionaliteiten/overzicht/ord-10-een-project-aan-een-order-koppelen.md) |
| ORD-11 | Het scherm Orders | aan op `/sales#orders`; in Command doorgestuurd | [ord-11-het-scherm-orders.md](functionaliteiten/overzicht/ord-11-het-scherm-orders.md) |
| ORD-12 | Een taak toevoegen vanuit Orders | aan | [ord-12-een-taak-toevoegen-vanuit-orders.md](functionaliteiten/overzicht/ord-12-een-taak-toevoegen-vanuit-orders.md) |
| ORD-13 | Orders voor DZT Regels | aan | [ord-13-orders-voor-dzt-regels.md](functionaliteiten/overzicht/ord-13-orders-voor-dzt-regels.md) |
| ORD-14 | Orders via de lokale MCP | aan, alleen lokaal | [ord-14-orders-via-de-lokale-mcp.md](functionaliteiten/overzicht/ord-14-orders-via-de-lokale-mcp.md) |
| ORD-15 | Inkooptaken vanzelf bij akkoord | aan | [ord-15-inkooptaken-vanzelf-bij-akkoord.md](functionaliteiten/inkoop-bij-orders/ord-15-inkooptaken-vanzelf-bij-akkoord.md) |
| ORD-16 | Maak inkooptaken met de knop | aan | [ord-16-maak-inkooptaken-met-de-knop.md](functionaliteiten/inkoop-bij-orders/ord-16-maak-inkooptaken-met-de-knop.md) |
| ORD-17 | Inkoopstatus vanzelf bij bestellen | schaduw (beleid `orders.inkoopstatus`, `schaduw`) | [ord-17-inkoopstatus-vanzelf-bij-bestellen.md](functionaliteiten/inkoop-bij-orders/ord-17-inkoopstatus-vanzelf-bij-bestellen.md) |
| ORD-18 | Inkoopstatus vanzelf bij een orderbevestiging | schaduw (beleid `orders.inkoopstatus`, `schaduw`) | [ord-18-inkoopstatus-vanzelf-bij-een-orderbevestiging.md](functionaliteiten/inkoop-bij-orders/ord-18-inkoopstatus-vanzelf-bij-een-orderbevestiging.md) |
| ORD-19 | Een automatische inkoopstatus ongedaan maken | aan; alleen effect als het beleid `aan` staat | [ord-19-een-automatische-inkoopstatus-ongedaan-maken.md](functionaliteiten/inkoop-bij-orders/ord-19-een-automatische-inkoopstatus-ongedaan-maken.md) |
| ORD-20 | De PO-ronde: PO-mails vinden en verwerken | schaduw (beleid `po`, `schaduw`) | [ord-20-de-po-ronde.md](functionaliteiten/po-binnen/ord-20-de-po-ronde.md) |
| ORD-21 | De PDF van een PO lezen | schaduw (beleid `po`) | [ord-21-de-pdf-van-een-po-lezen.md](functionaliteiten/po-binnen/ord-21-de-pdf-van-een-po-lezen.md) |
| ORD-22 | Een PO aan een offerte koppelen (de automaat) | schaduw (beleid `po`) | [ord-22-een-po-aan-een-offerte-koppelen.md](functionaliteiten/po-binnen/ord-22-een-po-aan-een-offerte-koppelen.md) |
| ORD-23 | De inkoopquote zoeken en vergelijken | schaduw (beleid `po`) | [ord-23-de-inkoopquote-zoeken-en-vergelijken.md](functionaliteiten/po-binnen/ord-23-de-inkoopquote-zoeken-en-vergelijken.md) |
| ORD-24 | Het factuurvoorstel bij een PO | achter beleid `po` (`schaduw`: niet gemaakt) | [ord-24-het-factuurvoorstel-bij-een-po.md](functionaliteiten/po-binnen/ord-24-het-factuurvoorstel-bij-een-po.md) |
| ORD-25 | De bestelling bij de distributeur als voorstel | achter beleid `po` (`schaduw`: niet gemaakt) | [ord-25-de-bestelling-bij-de-distributeur-als-voorstel.md](functionaliteiten/po-binnen/ord-25-de-bestelling-bij-de-distributeur-als-voorstel.md) |
| ORD-26 | De todo bij een PO | achter beleid `po` (`schaduw`: niet gemaakt) | [ord-26-de-todo-bij-een-po.md](functionaliteiten/po-binnen/ord-26-de-todo-bij-een-po.md) |
| ORD-27 | De inkooporders van een project lezen | flag `werk` (false) | [ord-27-de-inkooporders-van-een-project-lezen.md](functionaliteiten/inkooporders/ord-27-de-inkooporders-van-een-project-lezen.md) |
| ORD-28 | Het PO-formulier op een inkooptaak | flag `werk` (false) | [ord-28-het-po-formulier-op-een-inkooptaak.md](functionaliteiten/inkooporders/ord-28-het-po-formulier-op-een-inkooptaak.md) |
| ORD-29 | Een inkooporder maken | flag `werk` (false) | [ord-29-een-inkooporder-maken.md](functionaliteiten/inkooporders/ord-29-een-inkooporder-maken.md) |
| ORD-30 | Een inkooporder intrekken | flag `werk` (false) | [ord-30-een-inkooporder-intrekken.md](functionaliteiten/inkooporders/ord-30-een-inkooporder-intrekken.md) |
| ORD-31 | De PDF van een inkooporder openen | flag `werk` (false) | [ord-31-de-pdf-van-een-inkooporder-openen.md](functionaliteiten/inkooporders/ord-31-de-pdf-van-een-inkooporder-openen.md) |
| ORD-32 | Inkooporders via de teamkoppeling | aan in de teamkoppeling; routes achter flag `werk` (false) | [ord-32-inkooporders-via-de-teamkoppeling.md](functionaliteiten/inkooporders/ord-32-inkooporders-via-de-teamkoppeling.md) |

De routes van deze module en waar ze staan:

| Route | Functionaliteit |
|---|---|
| `GET /api/orders` (`orders/orders.mjs:275`) | ORD-01 tot en met ORD-08, ORD-13, ORD-14 |
| `POST /api/orders/:id/po` (`orders/orders.mjs:351`) | ORD-09, ORD-14 |
| `POST /api/orders/:id/project` (`orders/orders.mjs:374`) | ORD-10 |
| `POST /api/orders/:id/inkooptaken` (`orders/orders.mjs:389`) | ORD-16 |
| `POST /api/orderinkoop/:id/ongedaan` (`orders/orders.mjs:403`) | ORD-19 |
| `GET /api/inkooporders/:id` (`inkooporder/inkooporder.mjs:129`) | ORD-27, ORD-32 |
| `GET /api/inkoopordertaak/:id` (`inkooporder/inkooporder.mjs:137`) | ORD-28, ORD-32 |
| `POST /api/inkoopordertaak/:id` (`inkooporder/inkooporder.mjs:147`) | ORD-29, ORD-32 |
| `POST /api/inkooporder/:id/intrekken` (`inkooporder/inkooporder.mjs:202`) | ORD-30 |
| `GET /api/inkooporder/:id/pdf` (`inkooporder/inkooporder.mjs:223`) | ORD-31 |

`po/` heeft geen routes; het werkt via de taak `po` (ORD-20).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen bestand `offline-en-toestellen.md`: de module bewaart niets op het toestel en heeft geen wachtrij; alleen Command zet `/orders.js` in de cache (zie [flags en instellingen](flags-en-instellingen.md)).

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `klanten/inkoop.mjs` | `klanten` | 2 | 1 |
