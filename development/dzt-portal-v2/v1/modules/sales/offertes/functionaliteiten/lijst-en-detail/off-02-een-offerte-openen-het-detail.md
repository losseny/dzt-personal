# OFF-02 Een offerte openen: het detail

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de detailpagina van één offerte: kerncijfers (netto, totaal, status, geldig tot, verschil met de vorige vaste versie), de
  actieknoppen, de webpagina-kaart, de offerte zelf in een kader, de Gmail-kaart, de review, Nog uitzoeken en de bewerkbare blokken Document,
  Adressen, Scope, Hoofdstukken, Aanpak, Tekeningen, Specificatie en prijzen en Opmerkingen.
- **Stand in v1:** aan. Vier kaarten worden niet getoond: het offertedossier, de betaling, de controle van de kit en de lijst van
  uitgegeven versies staan op `sales/schermen.js:961` achter een `//` en komen dus niet in de pagina. `[gecontroleerd]`.
- **Wie:** `offerte.lezen` (`sales.mjs:689`). Zonder `tarief.lezen` geen calculatie, verbodenlijst en review; in de controle bij een
  gevonden verboden term alleen dat er iets gevonden is (`sales.mjs:692-698`).
- **Schermen:** `toonOfferte` in `sales/schermen.js:725-986`, op `#offerte/<id>`.
- **Routes, functie of taak:** `GET /api/offertes/:id` (`sales.mjs:688-719`); voor wie `tarief.lezen` heeft ook
  `GET /api/offertes/:id/dossier` (`sales/schermen.js:729`, route in `kantoor/dossier.mjs:215`).
- **Regels:** het antwoord bevat de versies, tekeningen, de webpagina van de lopende versie, de totalen en of de PDF bij de inhoud hoort
  (`sales.mjs:215-227`); `pdf_actueel` is waar als er een PDF is en de offerte een import is of de PDF na de laatste wijziging is gemaakt
  (`sales.mjs:225`). Verder de laatste Gmail-rij, of Gmail gekoppeld is, de facturen, de lopende projecten van de klant (voor het
  akkoordvenster), het geldende betalingsschema en waarom verwijderen niet kan (`sales.mjs:699-710`). Bij een import ook of de import zelf
  koppelde en wat er aan hangt (`sales.mjs:711-717`). De tegel Geldig tot kleurt rood na de datum en oranje binnen zeven dagen
  (`sales/schermen.js:877-886`). Velden zijn alleen te wijzigen bij een concept dat geen import is (`sales/schermen.js:730`).
- **Gegevens:** leest `offerte`, `klant`, `offerte_versie`, `offerte_tekening`, `offerte_mail`, `factuur`, `project`, `audit_event`; via
  `webVan` de tabellen van de webofferte.
- **Toets:** `toets.mjs:1403` (FUND-07), `toets-offerteimport.mjs:272`.
- **Zekerheid:** `[gecontroleerd]` voor de route en de opbouw; of de vier verborgen kaarten bewust uit staan is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/offertes/:id'`, `offerte()` | `sales.mjs:688`, `sales.mjs:215` |
| `toonOfferte`, `tegels`, `knoppen` | `sales/schermen.js:725`, `sales/schermen.js:881`, `sales/schermen.js:894` |
| De regel met `//` voor vier kaarten | `sales/schermen.js:961` |
