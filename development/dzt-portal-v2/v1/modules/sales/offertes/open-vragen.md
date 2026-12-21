# Offertes: open vragen, niet onderzocht en verkeerd ingedeeld

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens: de eigenaar of de opdrachtgever

1. Staan de kaarten Offertedossier, Betaling, Controle en Versies bewust uit op het detail (`sales/schermen.js:961`)? Zonder de kaart
   Betaling is het betalingsschema per offerte in het scherm niet te zetten.
2. Is de tekst Wie is DZT gekeurd (`offerte-lang.mjs:6`)?
3. Moet `producten-notion.mjs` blijven, nu er geen aanroep meer is (`server.mjs:1946`)?
4. Welke standaard geldt voor het betalingsschema: 40/40/20 in de code of 50/40/10 in het commentaar van migratie 1013?
5. Mag de rol techlead offertes opstellen en wijzigen (`migraties/1560-techlead-rechten.sql:20`), terwijl `CLAUDE.md:338` alleen een admin noemt?

## Buiten de code

- De stand van het beleid `offerteconcept` in productie (`schaduw`, `aan` of `uit`) `[onbekend]`.
- Of `UREN_PYTHON` in productie gezet is en welke Chrome de kit vindt `[onbekend]`.
- Welke rechten de rollen in productie hebben (zie [inventaris/rechten.md](../../../inventaris/rechten.md)) `[onbekend]`.
- Of de kit in Drive gelijk is aan de kopie in de repo (`offertekit/HERKOMST.md:31`) `[onbekend]`.
- Of en wanneer het beheerscript `scripts/offerte-versie-samenvoegen.mjs` (OFF-40) in productie met `--doe` is gedraaid en voor welke
  offertes `[onbekend]`; de audit `offerte.versies_samengevoegd` zou het tonen (`scripts/offerte-versie-samenvoegen.mjs:42`).
- Het recept `RECEPT.md` in Drive, waar de code en `CLAUDE.md` naar verwijzen (`CLAUDE.md:344-346`), staat niet in de repo.

## Niet onderzocht

- `sales/sales.css`, `offertekit/kit/rail.py`, het grootste deel van `offertekit/kit/build.py`, de assets.
- De inhoud van de voorwaarden (`voorwaarden/algemene-voorwaarden-v1-1.txt` na regel 15 en `-v1.txt`).
- De wachtrij van Command voor offerteroutes in `app.js`.
- De serverkant van de webpagina-kaart (`webofferte/`), het offertedossier (`kantoor/dossier.mjs`), `bijAkkoord` (`werk/projecten.mjs`),
  `careContract` (`care`), `maakInkooptaken` (`orders/inkooptaken.mjs`), `importKoppeling` (`klanten/routes.mjs`), `gmail.mjs`.
- Elke bewering in de toetsbestanden; alleen de koppen van de blokken zijn gelezen.

## Verkeerd ingedeeld (voorstel)

| Bestand of deel | Staat bij | Hoort volgens deze beschrijving bij | Waarom |
|---|---|---|---|
| `sales/schermen.js:989-2037` (Geld, Analyse, Amex, Facturen, Factuur, Inkoop, Care-contracten) | `offertes` (heel `sales/`) | `facturen`, `bank-en-amex`, `inkoop`, `care` | De routes en gegevens van die schermen horen bij die modules (`sales/schermen.js:1`, `sales/schermen.js:989`, `sales/schermen.js:1251`, `sales/schermen.js:1564`, `sales/schermen.js:1828`) |
| `sales/sales.js:88-101` (Bedrijf) en `sales/sales.js:102-147` (Licenties) | `offertes` | `bedrijf` en `project-uitvoering` | Eigen routes in `bedrijf/` en `licentie/` |
| `sales/schermen.js:2209-2238` (`dossierKaart`) | `offertes` | `kantoor-hulp` | De routes staan in `kantoor/dossier.mjs`; het commentaar zegt het zelf (`sales/schermen.js:5`) |
| `sales/sales.js`, `sales/sales.html`, `sales/sales.css` als geheel | `offertes` | een schil die meer modules draagt (Offertes, Orders, Geld, Bedrijf, Licenties) | De schil is van Sales als geheel (`sales/sales.html:6`) |
| `foto_verklein.py` | `notities` | (ook) `offertes` | De kop zegt "Productfoto verkleinen voor de offerte (26 okt 2026, producten.mjs)" en sinds 27 oktober ook tekeningen (`foto_verklein.py:3-7`); `producten.mjs:218` roept hem aan |
| Leveranciersroutes in `producten.mjs:391-459` | `offertes` | mogelijk `kantoor-hulp` (prijsaanvraag) | De lijst stuurt de prijsaanvraag van het Kantoor (`migraties/1587-leveranciers.sql:2-4`); de routes staan wel in `producten.mjs` |
| Het scherm Producten in `app.js:2624-2841` | `command` (`app.js`) | `offertes` | Het beheert de productcatalogus van deze module |
