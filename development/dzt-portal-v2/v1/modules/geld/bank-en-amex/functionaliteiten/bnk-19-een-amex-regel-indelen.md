# BNK-19 Een AMEX-regel indelen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een kaartregel op zakelijk of privé of terug naar nog indelen. Bij zakelijk ook categorie, project, btw-soort en land. Met onthouden geldt de keuze voor de tegenpartij en worden andere open regels meteen ingedeeld.
- **Stand in v1:** aan (`amex/amex.mjs:404-430`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:405`).
- **Schermen:** AMEX, knop Indelen of Wijzig met een venster (`sales/schermen.js:1129-1148`, `sales/schermen.js:1170`); Ja op een voorstel gebruikt dezelfde route (`sales/schermen.js:1150-1154`). Na een vergoeding staan er geen knoppen (`sales/schermen.js:1166`).
- **Routes, functie of taak:** `POST /api/amexindelen` (`amex/amex.mjs:404`).
- **Regels:**
  - `id` en een soort `null`, `zakelijk` of `prive` zijn verplicht (`amex/amex.mjs:406`).
  - Categorie, project, btw-soort en land tellen alleen bij zakelijk (`amex/amex.mjs:407-409`). Land is twee letters, btw-soort komt uit `BTW` (`amex/amex.mjs:28`, `amex/amex.mjs:411`). Categorie actief en project bestaand, anders 400 (`amex/amex.mjs:416-417`).
  - Ligt de regel in een vergoede periode, dan 409 (`amex/amex.mjs:414-415`).
  - `soort_bron` wordt `hand`, of leeg bij nog indelen (`amex/amex.mjs:418-419`).
  - Onthouden (het venster heeft het vinkje standaard aan, `sales/schermen.js:1135`): `geld_regel` krijgt soort, btw, land en de categorie; het project wordt niet onthouden (`amex/amex.mjs:421-425`). Daarna `deelIn` (BNK-20) over alle open regels; het antwoord `meer` geeft hoeveel (`amex/amex.mjs:426`, `amex/amex.mjs:429`).
  - Audit `amex.ingedeeld` met soort, onthouden en aantal (`amex/amex.mjs:428`).
- **Gegevens:** schrijft `amex_transactie`, `geld_regel`; leest `amex_vergoeding`, `geld_categorie`, `project`.
- **Toets:** `amex/toets.mjs:154`, `amex/toets.mjs:158`, `amex/toets.mjs:193`, `amex/toets.mjs:198`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexindelen'` | `amex/amex.mjs:404` |
| venster `indelen` | `sales/schermen.js:1129` |
