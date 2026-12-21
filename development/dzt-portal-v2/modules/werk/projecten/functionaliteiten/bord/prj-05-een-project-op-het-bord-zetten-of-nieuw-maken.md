# PRJ-05 Een project op het bord zetten of nieuw maken

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met + Project een bestaand actief project uit DZT op het bord zetten door een leider te kiezen, of (met `beheer.stamdata`) een nieuw project maken met naam, klant (bestaand of een nieuwe naam) en leider.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:175`).
- **Wie:** de kandidaten lezen: `werk.gebruiken`, geen partner (`werk/projecten.mjs:279`). Nieuw maken: ook `beheer.stamdata` (`werk/projecten.mjs:473`). Leider kan alleen zijn wie in `leidersVan` staat: het account van de eigenaar en de adressen uit `COLLEGAS` (`werk/projecten.mjs:42-44`, `kantoor/linear.mjs`; namen niet overgenomen).
- **Schermen:** Werk, `#projecten`, knop + Project, blad Project toevoegen (`nieuwProjectBlad`, `werk/scherm.js:2007-2041`); geen knop voor een partner (`werk/scherm.js:1982`).
- **Routes, functie of taak:** `GET /api/werkprojecten?kandidaten=1` (`werk/projecten.mjs:280-285`); `POST /api/werkprojecten` (`werk/projecten.mjs:471-493`); voor een bestaand project zet het scherm de leider met `PUT /api/werkprojecten/:id` (`werk/scherm.js:2036-2038`; zie PRJ-07).
- **Regels:**
  - Kandidaten: actieve, niet afgeronde projecten die nog niet op het bord staan; de klantenlijst alleen voor `beheer.stamdata` (`werk/projecten.mjs:281-284`).
  - Naam 2 tot 200 tekens; precies één van `klant_id` of `klant_naam`; de leider moet in de lijst staan (`werk/projecten.mjs:474-476`). De foutmelding noemt namen (`werk/projecten.mjs:476`; namen niet overgenomen).
  - Een bestaande klant moet actief zijn; heeft die klant al een lopend project met dezelfde naam, dan 409 tenzij `toch` (`werk/projecten.mjs:479-480`, `werk/dubbel.mjs:18-22`). Het scherm vraagt dan of er toch een tweede project moet komen (`werk/scherm.js:2029-2032`).
  - Een nieuwe klantnaam die al bestaat geeft 409 (`werk/projecten.mjs:483`); anders komt de klant erbij met audit `klant.aangemaakt` (`werk/projecten.mjs:484-485`).
  - Het project krijgt `factureerbaar` true en `facturatiemodel` `nacalculatie` (`werk/projecten.mjs:487`) en de vier actieve taken die het vaakst aan projecten hangen als urentaken (`werk/projecten.mjs:489-490`). Audit `project.aangemaakt` (`werk/projecten.mjs:491`).
- **Gegevens:** leest `project`, `klant`, `gebruiker`, `taak`, `project_taak`; schrijft `klant`, `project`, `project_taak`, `audit_event`.
- **Toets:** `werk/toets-nieuwproject.mjs` (in de keten, `package.json:18`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten'`, `leidersVan`, `geenDubbel` | `werk/projecten.mjs:471`, `werk/projecten.mjs:43`, `werk/dubbel.mjs:18` |
| `nieuwProjectBlad` | `werk/scherm.js:2007` |
