# ORD-22 Een PO aan een offerte koppelen (de automaat)

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de PO-regel zoekt de offerte bij de PO: een offerte van een klant van de afzender, niet afgewezen, in dezelfde valuta en met precies hetzelfde bedrag excl. btw. Uit het portaal en, zolang er een Harvest-sleutel is, uit de estimates van Harvest.
- **Stand in v1:** zoals ORD-20 (ook in de schaduw). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; het resultaat staat in Orders als PO van de automaat of als PO zonder order (ORD-01, ORD-07).
- **Routes, functie of taak:** `eenPo` stap 2 (`po/po.mjs:273-281`); `kiesOfferte` (`po/po.mjs:136-143`); `leesEstimates` en `vanEstimate` (`po/po.mjs:121-125`); `vanDzt` (`po/po.mjs:129-133`).
- **Regels:**
  - Offertes van het portaal: status `verstuurd` of `akkoord`, met datum of aanmaak in de laatste 365 dagen; estimates uit Harvest vanaf dezelfde dag (`po/po.mjs:274-277`).
  - Bedrag van een portaalofferte: de som van de regels; het aantal van een regel telt alleen als het een heel getal is, anders 1 (`po/po.mjs:126-133`). Bedrag van een estimate: totaal min btw (`po/po.mjs:123-125`).
  - Precies één offerte met dat bedrag: gekoppeld; meer: `meer_offertes`; geen: `geen_offerte` met de dichtstbijzijnde binnen 10 procent van het PO-bedrag als hint (`po/po.mjs:136-143`).
  - Gekoppeld: bron (`dzt` of `harvest`), id, nummer en klant in `po_order` (`po/po.mjs:281`).
  - Bij een estimate de klant in het portaal met die Harvest-koppeling; zonder klant de code `geen_klant` (`po/po.mjs:291-294`).
  - `leesEstimates` en `vanEstimate` worden ook gebruikt door de import van een Harvest-estimate in Offertes (`sales.mjs:30`, `sales.mjs:607`, `sales.mjs:612`).
- **Gegevens:** leest `offerte`, `klant`; Harvest API `/estimates` (alleen lezen); schrijft `po_order`.
- **Toets:** `po/toets.mjs:30-64`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kiesOfferte`, `vanEstimate`, `vanDzt`, `regelAantal`, `leesEstimates` | `po/po.mjs:136`, `po/po.mjs:123`, `po/po.mjs:129`, `po/po.mjs:127`, `po/po.mjs:121` |
