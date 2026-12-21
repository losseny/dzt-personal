# ORD-20 De PO-ronde: PO-mails vinden en verwerken

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke tien minuten zoekt de server binnengekomen mail met een PDF van een vaste PO-afzender en verwerkt die PO in stappen: lezen (ORD-21), koppelen aan een offerte (ORD-22), de inkoopquote ernaast leggen (ORD-23), een factuurvoorstel (ORD-24), een bestelvoorstel (ORD-25) en een todo (ORD-26). Een regel, geen model.
- **Stand in v1:** schaduw: beleid `po` in `mail_actie_beleid`, beginwaarde `schaduw` (`migraties/1136-po.sql:31`). In de schaduw lezen, koppelen en de quote zoeken en wordt dat vastgelegd in `po_order`; er wordt geen voorstel, bestelling of todo gemaakt (`po/po.mjs:17-18`, `po/po.mjs:295`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de taak werkt met de Gmail van de eigenaar (`server.mjs:1956-1961`).
- **Schermen:** geen scherm; de uitkomst is te zien in Orders (PO van de automaat, PO zonder order) en in Geld › Verkoop (het voorstel, module Facturen).
- **Routes, functie of taak:** de taak `po`, interval `10 * 60e3` (`server.mjs:1955-1961`); `poRonde` (`po/po.mjs:227-265`) en `eenPo` (`po/po.mjs:267-351`).
- **Regels:**
  - Beleid `uit` of geen eigenaar: niets (`po/po.mjs:228-229`).
  - Welke mail: inkomend, niet verwijderd bij de provider, van een adres uit `AFZENDERS`, de laatste 45 dagen, met een PDF-bijlage, zonder rij in `po_order` of met een rij die met een fout of halverwege bleef steken (code `bezig` ouder dan 30 minuten), minder dan drie pogingen en dezelfde stand als nu; oudste eerst, hooguit drie per ronde (`po/po.mjs:230-235`).
  - `AFZENDERS` bevat één vaste afzender met een patroon op de klantnaam (`po/po.mjs:31`, namen niet overgenomen).
  - Per mail eerst een rij `po_order` met code `bezig` (uniek per bericht); een rij die halverwege bleef steken telt als poging (`po/po.mjs:253-256`).
  - Een fout geeft code `fout:<code>` en een poging erbij (`po/po.mjs:259-260`); de eindcode komt in `po_order.code` (`po/po.mjs:261`).
  - Eindcodes: `geen_po`, `geen_offerte`, `meer_offertes`, `geen_klant`, in de schaduw `zou_alles` of `zou_factuur_<quotecode>`, `geen_notion`, `klaar`, `klaar_zonder_bestelling` (`po/po.mjs:270`, `po/po.mjs:294-295`, `po/po.mjs:346`, `po/po.mjs:350`).
  - Het log bevat alleen de stand en tellingen per code (`server.mjs:1960`, `po/po.mjs:264`).
  - Harvest alleen als het token en het account als geheim bestaan (`server.mjs:1957-1958`, namen van geheimen alleen).
- **Gegevens:** leest `mail_actie_beleid`, `mail_messages`, `mail_threads`, `gebruiker`; schrijft `po_order`.
- **Toets:** `po/toets.mjs` (puur, de delen); `po/toets-voorstel.mjs` (de ronde tegen de database); `orders/toets.mjs:257-286` (de rij zoals de ronde hem achterlaat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poRonde`, `eenPo`, `AFZENDERS` | `po/po.mjs:227`, `po/po.mjs:267`, `po/po.mjs:31` |
| De taak `po` | `server.mjs:1956` |
