# VND-04 De weging binnen een rang

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** binnen dezelfde rang komt bovenaan wat vandaag het meest telt. Elke zaak krijgt een punt per teken en een punt eraf als hij oud is.
- **Stand in v1:** aan, regel zonder AI (`vandaag/open.mjs:188-216`).
- **Wie:** de eigenaar, via [VND-01](vnd-01-de-lijst-open-opbouwen-op-de-server.md).
- **Schermen:** de volgorde op Open, op het startscherm en bij Lopende zaken (`vandaag/open.mjs:336-338`, `vandaag/overzicht.mjs:165-168`).
- **Routes, functie of taak:** `prioVan` (`vandaag/open.mjs:207`), toegepast in `bouwOpen` (`vandaag/open.mjs:588-589`).
- **Regels:**
  - Vijf tekens: urgent en vers (hooguit twee werkdagen, of een eigen keuze voor urgent), terug gevraagd vandaag, of een reis; iemand van buiten wacht of een stille klantzaak; een datum vandaag of hooguit `DEADLINE_OUD` = 14 dagen verstreken; geld (offerte, factuur, PO, order, sales of Finance); vandaag een afspraak over deze zaak (`vandaag/open.mjs:194`, `vandaag/open.mjs:208-213`).
  - Oud: zonder deadline, het laatste bericht van buiten meer dan `OUD_WD` = 5 werkdagen oud of de datum meer dan 14 dagen verstreken (`vandaag/open.mjs:194`, `vandaag/open.mjs:214`).
  - Binnen een rang: meeste punten eerst, oud achteraan; verder de volgorde van `teDoen` (`vandaag/open.mjs:589`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:1525`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `prioVan`, `OUD_WD`, `DEADLINE_OUD`, `GELD`, `PO` | `vandaag/open.mjs:194-216` |
