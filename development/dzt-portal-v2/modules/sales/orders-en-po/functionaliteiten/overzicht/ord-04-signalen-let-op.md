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
- **Gegevens:** leest `projectstap`, `projectstap_relatie`, `order_inkoop_actie`, `audit_event` en de inkoopwerklijst van `klanten/inkoop.mjs`.
- **Toets:** `orders/toets.mjs:41-116` (puur), `orders/toets.mjs:558-578` en `orders/toets.mjs:680-747` (uit de database).
- **Zekerheid:** `[gecontroleerd]`; wat `inkoopRegel` en `blokkadesVan` precies doen is niet gelezen (andere modules).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `orderSignalen`, de drempels | `orders/orders.mjs:85`, `orders/orders.mjs:34-38` |
| De subquery `io` voor `bestelling_zonder_regel` | `orders/orders.mjs:237-242` |
