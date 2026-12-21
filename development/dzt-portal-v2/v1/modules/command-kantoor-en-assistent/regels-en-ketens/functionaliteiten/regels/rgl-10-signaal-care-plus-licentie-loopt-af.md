# RGL-10 Signaal: Care Plus van een licentie loopt af

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een licentie waarvan Care Plus binnen 90 dagen afloopt geeft een signaal op Open; op de einddatum komt er opnieuw een (tot 30 dagen erna). Bij meer dan vijf wordt het één rij.
- **Stand in v1:** aan; regel `licentie-verloopt`, alleen voorstel (`regels/werkstromen.json:65-71`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; link `https://portal.dztechnologies.dev/sales#licenties` (`regels/kern.mjs:116`).
- **Routes, functie of taak:** trigger `licentie_verloopt` (`regels/kern.mjs:111-122`); `drempelVan` (`regels/kern.mjs:142-146`); bron `leesBijnaVerlopen` uit `licentie/licentie.mjs` (`regels/routes.mjs:14`, `regels/routes.mjs:67`).
- **Regels:**
  - `drempelVan`: `'90'` als de einddatum binnen `LICENTIE_VOORAF` (90) dagen ligt, `'0'` als hij verstreken is tot `LICENTIE_NA` (30) dagen erna, anders niets (`regels/kern.mjs:140-146`).
  - De sleutel draagt slc, einddatum en drempel; zo is er één rij per drempel (`regels/kern.mjs:119`).
  - Meer dan `LICENTIE_MAX` (5): één rij met een hash-sleutel (`regels/kern.mjs:117-118`).
  - Nooit een melding (`regels/kern.mjs:112`).
  - `drempelVan` wordt ook door de module Licenties gebruikt (`licentie/licentie.mjs:24`).
- **Gegevens:** via `leesBijnaVerlopen` (module Licenties, niet gelezen).
- **Toets:** `licentie/toets.mjs:73-74`, `regels/toets.mjs:147`.
- **Zekerheid:** `[gecontroleerd]` voor de trigger; wat `leesBijnaVerlopen` leest `[onbekend]` in deze module.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.licentie_verloopt`, `drempelVan` | `regels/kern.mjs:111`, `regels/kern.mjs:142` |
