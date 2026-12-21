# ORD-04 Signalen: Let op

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per order een lijst signalen (code en tekst) waar de keten hapert, met waar dat kan een leeftijd in werkdagen. Een signaal verandert niets.
- **Stand in v1:** aan (`orders/orders.mjs:340-341`). `[gecontroleerd]`.
- **Wie:** zoals ORD-01.
- **Schermen:** de kolom Let op (het eerste signaal en het aantal erna, met een kleur naar de dagen sinds de laatste beweging) (`orders/scherm.js:143`, `orders/scherm.js:135`); het veld Let op in de details (`orders/scherm.js:122`); de tab Inkoop stil (`orders/scherm.js:23`).
- **Routes, functie of taak:** `orderSignalen` (`orders/orders.mjs:85-125`), aangeroepen in `GET /api/orders` (`orders/orders.mjs:338-341`).
- **Regels:** de signalen van een order (voor een lopende offerte zie ORD-05):

| Code | Wanneer | Vindplaats |
|---|---|---|
| `po_bedrag` | nettobedrag van de offerte en PO-bedrag verschillen | `orders/orders.mjs:102` |
| `po_zonder_akkoord` | PO al `PO_AKKOORD_WERKDAGEN` (3) werkdagen binnen zonder akkoord | `orders/orders.mjs:103`, `orders/orders.mjs:34` |
| `akkoord_zonder_po` | akkoord al 3 werkdagen zonder PO | `orders/orders.mjs:104` |
| `geen_project` | geen project | `orders/orders.mjs:106` |
| `geen_inkoop` | project zonder inkoopregel, `INKOOP_WERKDAGEN` (5) werkdagen na akkoord of PO | `orders/orders.mjs:107`, `orders/orders.mjs:34` |
| `inkoop_stil` | een inkoopregel die niet binnen is, 5 werkdagen stil (uit `inkoopRegel` van `klanten/inkoop.mjs`) | `orders/orders.mjs:108`, `orders/orders.mjs:295` |
| `taak_wacht` | een projecttaak op wacht of geblokkeerd (uit `blokkadesVan` van `werk/kern.mjs`) | `orders/orders.mjs:109-112`, `orders/orders.mjs:341` |
| `niet_gefactureerd` | alles binnen, facturen aanwezig maar geen uitgegeven; zwijgt als Harvest niet gelezen is | `orders/orders.mjs:113-114` |
| `factuur_bedrag` | meer gefactureerd dan het nettobedrag | `orders/orders.mjs:116-117` |
| `factuur_dubbel` | een Harvest-factuur past op PO-nummer op meer orders | `orders/orders.mjs:118`, `orders/orders.mjs:340` |
| `factuur_twee_bronnen` | een conceptfactuur in Command en een in Harvest op dezelfde order | `orders/orders.mjs:119-122` |
| `bestelling_zonder_regel` | de automatische inkoopstatus kon geen inkoopregel kiezen (ORD-17, ORD-18) | `orders/orders.mjs:123`, `orders/orders.mjs:234-242` |

  - Leeftijd (`dagen`): werkdagen sinds de datum min de drempel; alleen bij `po_zonder_akkoord`, `akkoord_zonder_po`, `geen_project`, `geen_inkoop` en `inkoop_stil` (`orders/orders.mjs:98-108`).
  - Geen leeftijd meer als de order gefactureerd of betaald is of het project is afgerond; bij `akkoord_zonder_po` ook als de PO-stap is overgeslagen; bij `geen_inkoop` ook als de offerte geen artikelen heeft die inkoop zijn (`orders/orders.mjs:101`, `orders/orders.mjs:104`, `orders/orders.mjs:107`, `orders/orders.mjs:338-339`). `inkoop_stil` houdt zijn leeftijd altijd (`orders/orders.mjs:83`, `orders/orders.mjs:108`).
  - `bestelling_zonder_regel` verdwijnt als iemand daarna via `PUT /api/projectstappen/:id` een inkoopregel van het project zo ver zette of op klaar zette, anders na `ONZEKER_DAGEN` (30) dagen (`orders/orders.mjs:234-242`, `orders/orders.mjs:38`).
  - De werkdagen komen uit `werkdagenTussen` van `mail/stil.mjs` (`orders/orders.mjs:27`).
  - De inkoopregels komen uit `leesInkoopWerk` en `inkoopRegel` in `klanten/inkoop.mjs` (`orders/orders.mjs:28`, `orders/orders.mjs:295`). Dat bestand hoort sinds het besluit van Losseny van 21 december 2026 bij deze module; tot dan beschreef KLA-07 van de module Klanten het. Wat het doet:
  - `leesInkoopWerk` leest de tickets en dev-items in `werkitem` met een orderstatus (geen taak uit Linear, niet geannuleerd of dubbel) en de projecttaken in `projectstap` met een orderstatus. Wat klaar is, telt alleen als het in de laatste 60 dagen bewoog. De laatste beweging is bij een werkitem de nieuwste van aanmaken, de laatste wijziging in Linear en het laatste werkbericht; bij een projecttaak de nieuwste van de wijziging en de laatste opmerking. Alleen lezen; elke regel krijgt de vorm van een Linear-issue (`klanten/inkoop.mjs:111-133`).
  - `inkoopRegel` maakt van zo'n issue een inkoopregel. De orderstatus is het laagste label 1 tot en met 5 uit de labelgroep `orderstatus`; zonder zo'n label geen regel (`klanten/inkoop.mjs:37-44`). Binnen is status 5 of afgerond (`klanten/inkoop.mjs:46`). Stil is het aantal werkdagen sinds de laatste beweging (`klanten/inkoop.mjs:47`). Signaal rood bij nodig-op verstreken, of bij status 3 (besteld) en 3 werkdagen of meer stil; oranje bij nodig-op binnen 2 werkdagen; nooit als de regel binnen is (`klanten/inkoop.mjs:48-52`). Leverancier, nummer, SLC, nodig voor en verwacht komen uit de tabel in de omschrijving (`klanten/inkoop.mjs:53-56`).
  - `orderTabel` leest uit een omschrijving alleen de eerste tabel met de kop "Veld | Waarde"; de sleutel in kleine letters, de waarde hooguit 200 tekens, bij een dubbele sleutel de eerste; vet en links gaan eruit; zonder tabel blijft het leeg (`klanten/inkoop.mjs:22-35`). Ook gebruikt door de inkoopstatus (ORD-17), Ontvangst en Inkooporder (`orders/inkoopstatus.mjs:19`, `ontvangst/ontvangst.mjs:17`, `inkooporder/inkooporder.mjs:21`).
  - `inkoopOrde`: open eerst (rood, oranje, dan op status en nodig-op), binnen achteraan (`klanten/inkoop.mjs:97-99`). Ook gebruikt door het scherm-kanaal (`scherm/routes.mjs:22`).
  - Alleen het klantprofiel (KLA-07) gebruikt de lezing uit Linear: `leesInkoop` en `inkoopVan` (`klanten/routes.mjs:26`, `klanten/routes.mjs:298`, `klanten/routes.mjs:322`, `klanten/routes.mjs:330`). `leesInkoop` vraagt met de sleutel uit het geheim `linear-lezen` (`server.mjs:598`, `server.mjs:1716`) de issues met een label uit de groep `orderstatus`, niet geannuleerd, wat binnen is alleen van de laatste 60 dagen; hooguit 5 pagina's van 100, met 6 seconden per vraag; meer pagina's geeft "niet gelezen", nooit stil afgekapt (`klanten/inkoop.mjs:59-83`). Een lezing blijft 5 minuten bewaard in het geheugen, na een fout pas na een minuut opnieuw, één vraag tegelijk; ouder dan 30 minuten telt als niet gelezen (`null`) (`klanten/inkoop.mjs:14-17`, `klanten/inkoop.mjs:85-94`). In het log alleen codes (`klanten/inkoop.mjs:81`). `inkoopVan` geeft de regels van één project: via de project-id aan het eind van de URL van het Linear-project of via `project_id`, nooit op naam (`klanten/inkoop.mjs:19-20`, `klanten/inkoop.mjs:101-109`).
- **Gegevens:** leest `projectstap`, `projectstap_relatie`, `order_inkoop_actie`, `audit_event` en via `leesInkoopWerk` ook `werkitem`, `werkbericht`, `werk_linear_project` en `projectstap_opmerking` (`klanten/inkoop.mjs:120-128`). De lezing uit Linear (alleen voor KLA-07) vraagt de Linear-API (`klanten/inkoop.mjs:71`).
- **Toets:** `orders/toets.mjs:41-116` (puur), `orders/toets.mjs:558-578` en `orders/toets.mjs:680-747` (uit de database). `klanten/inkoop.mjs` zelf: `klanten/toets.mjs:8`, `klanten/toets.mjs:279`, `klanten/toets.mjs:354`, `klanten/toets.mjs:363`.
- **Zekerheid:** `[gecontroleerd]`; `klanten/inkoop.mjs` is op 21 december 2026 helemaal gelezen in de kopie op het meetpunt. Wat `blokkadesVan` precies doet, is niet gelezen (module Service).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `orderSignalen`, de drempels | `orders/orders.mjs:85`, `orders/orders.mjs:34-38` |
| De subquery `io` voor `bestelling_zonder_regel` | `orders/orders.mjs:237-242` |
| `leesInkoopWerk`, `inkoopRegel`, `orderTabel`, `inkoopOrde`, `leesInkoop`, `inkoopVan` | `klanten/inkoop.mjs:118`, `klanten/inkoop.mjs:42`, `klanten/inkoop.mjs:23`, `klanten/inkoop.mjs:99`, `klanten/inkoop.mjs:89`, `klanten/inkoop.mjs:105` |
