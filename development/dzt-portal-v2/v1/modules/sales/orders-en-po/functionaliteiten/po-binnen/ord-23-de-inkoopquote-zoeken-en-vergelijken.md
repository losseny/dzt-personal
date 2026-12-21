# ORD-23 De inkoopquote zoeken en vergelijken

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een gekoppelde offerte zoekt de regel in de Gmail van de eigenaar de reseller quotes van de leverancier, kiest de quote die bij de offerteregels hoort en meldt verschillen: een offerteregel die niet in de quote staat, of een inkoop die duurder is dan de verkoop.
- **Stand in v1:** zoals ORD-20 (ook in de schaduw). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de verschillen komen in `po_order.verschillen` en in de todo (ORD-26).
- **Routes, functie of taak:** `eenPo` stap 4 (`po/po.mjs:283-290`); `leesQuotes` per ronde (`po/po.mjs:238-249`); `leesQuote` (`po/po.mjs:69-82`); `inkoopRegels` (`po/po.mjs:85-92`); `kiesQuote` (`po/po.mjs:99-107`); `vergelijk` (`po/po.mjs:110-118`).
- **Regels:**
  - Zoekopdracht in Gmail: bijlagen met de naam "Reseller Quote" van de laatste 180 dagen, hooguit 30 berichten; één keer per ronde (`po/po.mjs:35`, `po/po.mjs:238-249`).
  - `leesQuote` herkent alleen de vaste opbouw van één leverancier; regels met aantal 0 vallen weg (`po/po.mjs:68-82`).
  - Inkoopregels van de offerte: regels met een artikelcode vooraan, met bedrag en aantal groter dan 0; looptijd uit "<n> Month" (`po/po.mjs:85-92`). Zonder zulke regels: code `geen_inkoopregels` (`po/po.mjs:287`).
  - Een quote past als elke quoteregel (code, looptijd, aantal) een offerteregel is; de quote met de meeste regels wint; gelijk is `meer_quotes`; niets is `geen_quote`; dezelfde quote in twee mails telt één keer (`po/po.mjs:95-107`).
  - Verschillen: `niet_in_quote` en `verlies` (`po/po.mjs:110-118`). Quotenummer en verschillen gaan in `po_order` (`po/po.mjs:289`).
  - `inkoopRegels` wordt ook gebruikt door ORD-15; `leesQuote` door de module Licenties (`orders/inkooptaken.mjs:23`, `licentie/licentie.mjs:23`).
- **Gegevens:** Gmail (alleen lezen); schrijft `po_order`.
- **Toets:** `po/toets.mjs:65-75`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesQuote`, `inkoopRegels`, `kiesQuote`, `vergelijk`, `QUOTES` | `po/po.mjs:69`, `po/po.mjs:85`, `po/po.mjs:99`, `po/po.mjs:110`, `po/po.mjs:35` |
