# Orders en PO: gegevens

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Er is geen ordertabel en geen opgeslagen orderstatus: een order is een rij in `offerte` met akkoord of een PO; alles daarover wordt bij het lezen afgeleid (`orders/orders.mjs:4-6`, `migraties/1156-orders.sql:1-2`).

## Eigen tabellen en kolommen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `po_order` | Eén rij per PO-mail van de automaat: stand (`schaduw`, `aan`), PO-nummer, klant, bedrag, offerte (bron `harvest` of `dzt`, id, nummer), Harvest-factuur (id, nummer), quotenummer, concept-id, todo-id, verschillen, code, pogingen; sinds 1338 het factuurvoorstel met stand (`open`, `ja`, `nee`), wie en wanneer en het concept | `migraties/1136-po.sql:5-25`; `migraties/1338-po-factuurvoorstel.sql:5-11` | geschreven door `po/po.mjs`; gelezen door `orders/orders.mjs`, `orders/inkoopstatus.mjs`; voorstel Ja en Nee in `facturen.mjs:443-476` (module Facturen) |
| `offerte.po_nummer`, `po_datum`, `po_thread` | De PO van de hand | `migraties/1156-orders.sql:4-8` | `orders/orders.mjs` (schrijft); gelezen door `orders/inkoopstatus.mjs:125` |
| `offerte.harvest_estimate_id` | Welke Harvest-estimate een geïmporteerde offerte is | `migraties/1158-offerte-harvest-estimate.sql:4` | geschreven door de import (module Offertes); gelezen door `orders/orders.mjs:216`, `orders/orders.mjs:259` |
| `order_inkoop_actie` | Het logboek van de automatische inkoopstatus: unieke sleutel, stap, offerte, trigger, van, naar, stand (`schaduw`, `gedaan`, `ongedaan`, `overgeslagen`), code, tijd | `migraties/1157-orders-inkoopstatus.sql:4-16`; `naar` mag 5 sinds `migraties/1261-ontvangst-digitaal.sql:4-5`; trigger `licentie` en offerte leeg mogelijk sinds `migraties/1331-project-auto.sql:64-66` | geschreven door `orders/inkoopstatus.mjs`; gelezen en bijgewerkt door `orders/orders.mjs`; trigger `licentie` door de module Project-uitvoering |
| `inkooporder` | Eén PO aan een leverancier: nummer `PO-JJJJ-NNN`, project, stap, leverancier, offertenummer van de leverancier, leverdatum, afleveradres, of het het kantoor is, opmerking, regels (JSON zonder bedrag), taal, PDF, Drive-bestand, `orderstatus_voor`, wie en wanneer gemaakt en ingetrokken | `migraties/1410-inkooporder.sql:5-27` | `inkooporder/inkooporder.mjs`; gelezen door `orders/orders.mjs` via `posPerProject` |
| `mail_actie_beleid` (rijen `po` en `orders.inkoopstatus`) | De stand `uit`, `schaduw` of `aan` van de twee regels | tabel `migraties/118-mail-acties.sql:12`; rijen `migraties/1136-po.sql:31`, `migraties/1157-orders-inkoopstatus.sql:19` | gelezen door `po/po.mjs:228`, `orders/inkoopstatus.mjs:58`, `mail/acties.mjs:338` |
| `mail_drafts.bijlage` en voorstel `po` | De bijlage-verwijzing van het bestelvoorstel | `migraties/1136-po.sql:35-37` | geschreven door `po/po.mjs:339` |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Gemaakt in | Gebruik |
|---|---|---|
| `offerte`, `offerte_versie`, `klant`, `project` | `001-basis.sql`, `005-offerteversies.sql`, `001-basis.sql`, `001-basis.sql` | gelezen; `offerte.project_id` en `row_version` geschreven door `orders/orders.mjs:367`, `orders/orders.mjs:382`; `project.row_version` door alle drie de schrijvers |
| `projectstap` (kolom `orderstatus` 1 tot 5) | `1046-projectsoort.sql`; kolom `migraties/1151-projectstap-enige-taak.sql:7` | gelezen; geschreven door `orders/inkooptaken.mjs:107`, `orders/inkoopstatus.mjs:100`, `orders/orders.mjs:411`, `inkooporder/inkooporder.mjs:184`, `inkooporder/inkooporder.mjs:212` |
| `werkitem` (kolom `orderstatus`) | `1020-werk.sql`; kolom `migraties/1099-werk-brug-inkoop.sql:13` | alleen gelezen, ook door `leesInkoopWerk` (`klanten/inkoop.mjs:120-124`) |
| `werkbericht`, `werk_linear_project`, `projectstap_opmerking` | `1020-werk.sql`, `1020-werk.sql`, `1057-projecttaak-opmerking.sql` | alleen gelezen door `leesInkoopWerk` voor de laatste beweging en het Linear-project (`klanten/inkoop.mjs:121-126`) |
| `projectfase`, `projectstap_relatie`, `project_partner` | `1020-werk.sql`, `1151-projectstap-enige-taak.sql`, `1139-partner.sql` | alleen gelezen |
| `factuur`, `factuur_regel`, `factuur_mail` | `011-facturen.sql`, `011-facturen.sql`, `015-factuur-mail-betaling.sql` | alleen gelezen |
| `harvest_factuur` | `1317-harvest-facturen.sql` | gelezen door `po/po.mjs:305` en via `harvestUitArchief` (`harvest.mjs:211-219`) |
| `care_contract` | `023-care-contracten.sql` | gelezen door `orders/orders.mjs:201` |
| `offerte_inkoop` | `510-offertedossier.sql` | gelezen door `orders/inkoopstatus.mjs:79` |
| `product`, `product_prijs` | `013-producten.sql` | gelezen door `orders/inkooptaken.mjs:87-89` |
| `instelling` (sleutel `bedrijf`) | `011-facturen.sql` | gelezen door `inkooporder/inkooporder.mjs:125` |
| `mail_messages`, `mail_threads`, `mailboxes`, `mailbox_grants`, `app_users` | `101-mail-basis.sql` | gelezen |
| `mail_drafts` | `106-mail-concepten.sql` | gelezen door `orders/inkoopstatus.mjs:115`; geschreven via de conceptenlaag en `po/po.mjs:339` |
| `audit_event` | `004-audit-en-idempotentie.sql` | geschreven via `audit`; gelezen als geheugen in `orders/inkooptaken.mjs:79`, `orders/inkooptaken.mjs:83` en `orders/orders.mjs:239-241` |
| `gebruiker` | `001-basis.sql` | gelezen |
| `feature_flag` (sleutel `werk`) | `006-koppelingen-en-flags.sql` | via `vlag` (`inkooporder/inkooporder.mjs:119`) |

## Eenheden en vaste afspraken

- Bedragen in centen; in `GET /api/orders` als tekst (`orders/orders.mjs:310`, `orders/orders.mjs:322`); bedragen excl. btw (`orders/orders.mjs:180`, `po/po.mjs:122`).
- Orderstatus van een inkoopregel: 1 offerte, 2 akkoord, 3 besteld, 4 bevestigd, 5 binnen; een taak op `klaar` telt als 5 (`orders/orders.mjs:48-49`, `orders/orders.mjs:219`).
- Datums als `JJJJ-MM-DD` in de tijdzone Europe/Amsterdam (`orders/orders.mjs:39`, `inkooporder/inkooporder.mjs:28`, `klanten/inkoop.mjs:15`). De vindplaats in `klanten/inkoop.mjs` is op 21 december 2026 verhuisd uit [gegevens van Klanten](../../klanten/klanten/gegevens.md).
- Werkdagen via `werkdagenTussen` (`orders/orders.mjs:27`).
- Een inkooporder bevat nooit een bedrag, ook niet in de database (`migraties/1410-inkooporder.sql:16`).
