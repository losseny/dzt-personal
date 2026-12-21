# Orders en PO: flags en instellingen

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Schakelaars

| Sleutel | Waar | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|---|
| `po` | `mail_actie_beleid` | De PO-ronde: `uit` niets; `schaduw` lezen, koppelen en quote zoeken, vastleggen in `po_order`; `aan` ook voorstel, bestelling en todo | `schaduw` | `migraties/1136-po.sql:31`, `po/po.mjs:228-229`, `po/po.mjs:295` |
| `orders.inkoopstatus` | `mail_actie_beleid` | De automatische inkoopstatus bij bestellen en bevestigen (en bij licenties): `uit` niets; `schaduw` alleen vastleggen; `aan` uitvoeren | `schaduw` | `migraties/1157-orders-inkoopstatus.sql:19`, `orders/inkoopstatus.mjs:22`, `orders/inkoopstatus.mjs:58-59`, `mail/acties.mjs:338` |
| `werk` | `feature_flag` | De routes van inkooporders (uit = 404) | false | `migraties/1020-werk.sql:135`, `werk/spiegel.mjs:19`, `inkooporder/inkooporder.mjs:119` |

Het orderoverzicht en de inkooptaken bij akkoord hebben geen schakelaar.

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| `PO_AKKOORD_WERKDAGEN` | 3 werkdagen | `orders/orders.mjs:34` |
| `INKOOP_WERKDAGEN` | 5 werkdagen | `orders/orders.mjs:34` |
| `OFFERTE_ZONDER_PO_DAGEN` | 14 kalenderdagen | `orders/orders.mjs:36` |
| `ONZEKER_DAGEN` | 30 dagen | `orders/orders.mjs:38` |
| `OFFERTE_DAGEN` (lopende offertes) | 180 dagen | `orders/orders.mjs:45` |
| `HARVEST_WACHT_MS` | 5000 ms | `orders/orders.mjs:47` |
| PO zonder order | hooguit 50 | `orders/orders.mjs:261` |
| PO-nummer met de hand | hooguit 60 tekens; datum hooguit een jaar vooruit | `orders/orders.mjs:356`, `orders/orders.mjs:364` |
| `MAX_PER_DAG` automatische inkoopstatus | 20 per dag | `orders/inkoopstatus.mjs:22` |
| Inkooptaak: titel, tekst | 500 tekens, 20000 tekens; artikelnaam 200; leverancier uit de catalogus 80 | `orders/inkooptaken.mjs:108`, `orders/inkooptaken.mjs:64`, `orders/inkooptaken.mjs:58` |
| Orderstatus van een nieuwe inkooptaak | 2 met leverancier, 1 zonder | `orders/inkooptaken.mjs:27` |
| PO-ronde: mail | de laatste 45 dagen, hooguit 3 per ronde, hooguit 3 pogingen, `bezig` ouder dan 30 minuten telt als vastgelopen | `po/po.mjs:232-235` |
| PO-ronde: offertes | de laatste 365 dagen | `po/po.mjs:274` |
| PO-ronde: hint bij geen offerte | binnen 10 procent van het PO-bedrag | `po/po.mjs:142` |
| PO-ronde: quotes | bijlage "Reseller Quote", de laatste 180 dagen, 30 berichten | `po/po.mjs:35`, `po/po.mjs:242` |
| PO-ronde: quote oud | ouder dan 30 dagen: vraag of de prijs nog geldt | `po/po.mjs:177`, `po/po.mjs:182` |
| PO-ronde: betaaltermijnen | 15, 30, 45, 60 dagen, anders de vorige of `net 30` | `po/po.mjs:36`, `po/po.mjs:157` |
| PDF-script | gestopt na 20 seconden | `po/po.mjs:212` |
| Inkooporder: regels | 1 tot 200; omschrijving 300; code 60; aantal 1 tot 100000 | `inkooporder/inkooporder.mjs:26`, `inkooporder/inkooporder.mjs:61-71` |
| Inkooporder: velden | leverancier 200, offertenummer 100, opmerking 2000, afleveradres 500 | `inkooporder/inkooporder.mjs:154-164` |
| Inkooporder: nummer | `PO-<jaar>-<NNN>`, drie tot zes cijfers in de database | `inkooporder/inkooporder.mjs:173`, `migraties/1410-inkooporder.sql:7` |
| Inkooporder: Drive-map | submap die eindigt op `Intern DZT (nooit delen)` | `inkooporder/inkooporder.mjs:25`, `inkooporder/inkooporder.mjs:103` |
| Inkoop uit Linear (`klanten/inkoop.mjs`, alleen voor het klantprofiel, KLA-07) | 5 minuten bewaard, na een fout pas na een minuut opnieuw, ouder dan 30 minuten niet gelezen, hooguit 5 pagina's van 100, 6 seconden per vraag, wat binnen is alleen van de laatste 60 dagen | `klanten/inkoop.mjs:14`, `klanten/inkoop.mjs:59-61`, `klanten/inkoop.mjs:72` |
| Inkoop uit `werkitem` en `projectstap` | wat klaar is, alleen als het in de laatste 60 dagen bewoog | `klanten/inkoop.mjs:14`, `klanten/inkoop.mjs:128` |
| Signaal van een inkoopregel | rood bij nodig-op verstreken, of bij status 3 (besteld) en 3 werkdagen of meer geen update; oranje bij nodig-op binnen 2 werkdagen; geen signaal als de regel binnen is | `klanten/inkoop.mjs:46-52` |

De drie regels hierboven over de inkoop zijn op 21 december 2026 verhuisd uit [flags en instellingen van Klanten](../../klanten/klanten/flags-en-instellingen.md), omdat `klanten/inkoop.mjs` sindsdien bij deze module hoort (zie [ORD-04](functionaliteiten/overzicht/ord-04-signalen-let-op.md)). Welke bron het klantprofiel leest, hangt af van de flag `werk.schrijver`; die staat bij Klanten.

## Andere instellingen

| Instelling | Wat | Vindplaats |
|---|---|---|
| `AFZENDERS` | De afzenders van een PO; één vaste regel in de code (namen niet overgenomen) | `po/po.mjs:31` |
| `bestelling()` | Het besteladres en de cc uit `LEVERANCIERS` (adressen niet overgenomen) | `po/po.mjs:34` |
| `UREN_PYTHON` (omgeving) | Het pad van Python voor het PDF-script; zonder: een vast pad (naam niet overgenomen) | `po/po.mjs:28` |
| Geheimen `harvest-token`, `harvest-account` | Harvest voor de PO-ronde; zonder geen estimates | `server.mjs:1957-1958` |
| Drive-toestemming voor de documentatiemap | Zonder geen inkooporder | `inkooporder/inkooporder.mjs:167-168` |
| `instelling` `bedrijf` | Kantooradres en bedrijfsgegevens op de inkooporder | `inkooporder/inkooporder.mjs:125`, `inkooporder/inkooporder.mjs:94-95` |

## In het geheugen van de server

De lezing van de inkoop uit Linear (`leesInkoop`, alleen voor het klantprofiel, KLA-07) staat in het geheugen van het proces en is na een herstart weg (`klanten/inkoop.mjs:16-17`). Verhuisd uit [flags en instellingen van Klanten](../../klanten/klanten/flags-en-instellingen.md) op 21 december 2026.

## Op het toestel

Het scherm Orders bewaart niets in de browser; welke rijen open zijn staat in het geheugen van de pagina (`orders/scherm.js:28`). Command zet `/orders.js` in de cache van zijn servicewerker (`sw.js:12`).
