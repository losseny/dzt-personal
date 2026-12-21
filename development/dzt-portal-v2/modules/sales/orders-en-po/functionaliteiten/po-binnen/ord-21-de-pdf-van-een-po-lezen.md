# ORD-21 De PDF van een PO lezen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eerste PDF uit de mail wordt met een Python-script tot tekst gemaakt en de velden worden op vaste patronen eruit gehaald: PO-nummer, datum, bedrag excl. btw, valuta, betaaltermijn, omschrijving, afleveradres, factuuradres, btw-nummer en het adres voor facturen.
- **Stand in v1:** zoals ORD-20 (ook in de schaduw). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `pdfTekst` (`po/po.mjs:208-220`) start `po/pdftekst.py` (`po/pdftekst.py:1-21`); `leesPo` (`po/po.mjs:50-66`); aangeroepen in `eenPo` (`po/po.mjs:268-271`).
- **Regels:**
  - Het script leest de PDF van stdin met PyMuPDF uit `offertekit/pylib`, schrijft één JSON-regel en bij een fout niets, ook niets op stderr (`po/pdftekst.py:7-8`, `po/pdftekst.py:14-21`).
  - Python: de omgevingsvariabele `UREN_PYTHON`, anders een vast pad op een Windows-machine (`po/po.mjs:28`, naam in het pad niet overgenomen). Na 20 seconden wordt het proces gestopt; een fout geeft `null` (`po/po.mjs:212`, `po/po.mjs:216-217`).
  - `leesPo` herkent alleen de vorm van één inkoopsysteem: zonder `PO Number: PO<cijfers>` en `Total Before Tax` geen PO (code `geen_po`) (`po/po.mjs:45-55`, `po/po.mjs:270`).
  - Datum in Amerikaanse vorm wordt `JJJJ-MM-DD`; bedrag in centen (`po/po.mjs:39-42`, `po/po.mjs:59`).
  - Na het lezen worden PO-nummer, bedrag en klant in `po_order` gezet (`po/po.mjs:271`).
  - `pdfTekst` wordt ook gebruikt door de import van offertes, inkoopfacturen en licenties (`sales.mjs:30`, `inkoop/inkoop.mjs:187`, `server.mjs:1974`, `licentie/licentie.mjs:397`).
- **Gegevens:** schrijft `po_order`.
- **Toets:** `po/toets.mjs:1-29` met de echte PDF-tekst als vaste invoer in `po/toets-bron.json` (namen niet overgenomen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pdfTekst`, `leesPo`, `adresRegels`, `usDatum` | `po/po.mjs:208`, `po/po.mjs:50`, `po/po.mjs:46`, `po/po.mjs:42` |
| Het script | `po/pdftekst.py:16` |
