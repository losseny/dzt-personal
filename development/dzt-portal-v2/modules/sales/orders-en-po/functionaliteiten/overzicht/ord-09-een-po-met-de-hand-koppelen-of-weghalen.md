# ORD-09 Een PO met de hand koppelen, wijzigen of weghalen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar hangt het PO-nummer van de klant aan een offerte, met datum en eventueel het mailgesprek. Daarmee wordt de offerte een order. Hij kan het nummer ook wijzigen of weghalen. De offertestatus verandert niet.
- **Stand in v1:** aan (`orders/orders.mjs:351-371`). `[gecontroleerd]`.
- **Wie:** de eigenaar. De functie `poort` laat hier ook het agent-account door, maar weigert dan het weghalen (`orders/orders.mjs:352`, `orders/orders.mjs:357`); het agent-account komt niet bij de route omdat `AGENT_ROUTES` hem niet kent (`server.mjs:380-388`; zie [verschillen](../../verschillen-documentatie-en-code.md)).
- **Schermen:** het venster PO koppelen in de details van Orders (knop PO koppelen of Wijzig, ook als de automaat een PO vond), met PO-nummer, datum (standaard vandaag), een keuzelijst van de laatste mailgesprekken van de klant en de knop PO weghalen bij een PO van de hand (`orders/scherm.js:34-60`, `orders/scherm.js:113`). Op het portaal zonder keuzelijst van gesprekken (`sales/sales.js:87`, `orders/scherm.js:9`, `orders/scherm.js:39`).
- **Routes, functie of taak:** `POST /api/orders/:id/po` (`orders/orders.mjs:351-371`); ook de lokale MCP-tool `order_po_koppelen` (ORD-14).
- **Regels:**
  - `row_version` verplicht en gelijk aan die van de offerte, anders 409; de offerte wordt vergrendeld; een afgewezen of vervallen offerte geeft 409 (`orders/orders.mjs:266-273`).
  - PO-nummer: tekst, na trimmen hooguit 60 tekens; leeg betekent weghalen (`orders/orders.mjs:354-356`). Ook de database eist 1 tot 60 tekens en geen datum zonder nummer (`migraties/1156-orders.sql:5`, `migraties/1156-orders.sql:8`).
  - Datum: `JJJJ-MM-DD` en hooguit een jaar vooruit (`orders/orders.mjs:363-364`).
  - Gesprek: een bestaand `mail_threads.id`; of een Gmail-thread-id (`gmail_thread`) dat de route zelf omzet; een onbekend Gmail-gesprek is geen fout en geeft `gesprek: 'niet gevonden'` (`orders/orders.mjs:358-366`, `orders/orders.mjs:370`).
  - Schrijft `po_nummer`, `po_datum`, `po_thread` en verhoogt `row_version`; `offerte.gewijzigd` blijft ongemoeid (`orders/orders.mjs:349`, `orders/orders.mjs:367-368`).
  - Audit `order.po` of `order.po_gewist` met alleen het gesprek-id en de versie (`orders/orders.mjs:369`).
  - Het scherm weigert een leeg nummer bij Koppel en stuurt geen Idempotency-Key mee (`orders/scherm.js:49`, `orders/scherm.js:53`).
- **Gegevens:** schrijft `offerte`; leest `mail_threads`.
- **Toets:** `orders/toets.mjs:431-447`, `orders/toets.mjs:466-480`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/orders/:id/po'`, `slot`, `poVenster` | `orders/orders.mjs:351`, `orders/orders.mjs:266`, `orders/scherm.js:34` |
