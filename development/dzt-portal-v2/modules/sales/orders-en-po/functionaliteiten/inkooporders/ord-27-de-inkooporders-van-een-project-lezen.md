# ORD-27 De inkooporders van een project lezen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per project de inkooporders (PO's aan een leverancier) met nummer, leverancier, offertenummer van de leverancier, leverdatum, wie hem maakte, ingetrokken, Drive-link en PDF, plus de open inkooptaken waarop een PO kan.
- **Stand in v1:** achter de flag `werk`, beginwaarde false (`inkooporder/inkooporder.mjs:119`, `werk/spiegel.mjs:19`, `migraties/1020-werk.sql:135`). `[gecontroleerd]`.
- **Wie:** het team: `werk.gebruiken`, niet de rol stagiair, partner of klant en niet het agent-account; anders 404 (`inkooporder/inkooporder.mjs:119`).
- **Schermen:** `/inkooporder#project/<id>` met de lijst PO maken (open inkooptaken) en PO's van dit project (`inkooporder/scherm.js:16-25`); de knop PO's op de projectpagina in Werk, niet voor een partner of stagiair (`werk/scherm.js:2210`); in Orders het veld Inkooporders met de knop Alle (`orders/scherm.js:115-117`).
- **Routes, functie of taak:** `GET /api/inkooporders/:id` (`inkooporder/inkooporder.mjs:129-135`); voor Orders `posPerProject` (`inkooporder/inkooporder.mjs:233-239`, `orders/orders.mjs:298`).
- **Regels:**
  - Onbekend project 404 (`inkooporder/inkooporder.mjs:131-132`).
  - Inkooptaken: projecttaken met een orderstatus die niet klaar zijn (`inkooporder/inkooporder.mjs:133`).
  - PO's nieuwste eerst, met `drive` (link) en `pdf` (route) (`inkooporder/inkooporder.mjs:122-124`, `inkooporder/inkooporder.mjs:134`).
  - `posPerProject` geeft per project id, nummer, leverancier en ingetrokken, zonder rechtencontrole: de aanroeper (ORD-01) is alleen de eigenaar (`inkooporder/inkooporder.mjs:233-239`).
- **Gegevens:** leest `project`, `klant`, `projectstap`, `inkooporder`, `gebruiker`; `feature_flag`.
- **Toets:** `inkooporder/toets.mjs:75-86`, `inkooporder/toets.mjs:122-128`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/inkooporders/:id'`, `team`, `LIJST`, `rij`, `posPerProject` | `inkooporder/inkooporder.mjs:129`, `inkooporder/inkooporder.mjs:119`, `inkooporder/inkooporder.mjs:122`, `inkooporder/inkooporder.mjs:124`, `inkooporder/inkooporder.mjs:233` |
| Het scherm | `inkooporder/scherm.js:16` |
