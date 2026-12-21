# PUI-37 Een los pakket koppelen of weghalen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pakket zonder project hangt het team aan een open inkoopregel, of haalt het weg als het niet van DZT is.
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** alleen `werk.gebruiken` (`ontvangst/ontvangst.mjs:205`, `ontvangst/ontvangst.mjs:215`).
- **Schermen:** keuzelijst Hoort bij… en de link Niet van ons, weghalen bij een los pakket op `/onderweg` (`ontvangst/scherm.js:55-71`).
- **Routes, functie of taak:** `POST /api/ontvangst/:id/koppel` (`ontvangst/ontvangst.mjs:204-213`), `POST /api/ontvangst/:id/weg` (`ontvangst/ontvangst.mjs:214-219`).
- **Regels:**
  - Koppelen alleen aan een regel op 3 of 4, niet klaar, van een lopend project, die nog geen pakket heeft (409) (`ontvangst/ontvangst.mjs:207-209`).
  - Alleen een pakket zonder regel met stand `onderweg` (`ontvangst/ontvangst.mjs:210`, `ontvangst/ontvangst.mjs:216`).
  - Weghalen zet stand `weg`; er wordt niets gewist (`ontvangst/ontvangst.mjs:216`).
  - Audit `ontvangst.koppel` en `ontvangst.weg` (`ontvangst/ontvangst.mjs:211`, `ontvangst/ontvangst.mjs:217`).
- **Gegevens:** schrijft `ontvangst`; leest `projectstap`, `project`.
- **Toets:** `ontvangst/toets.mjs:97`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/ontvangst/:id/koppel'`, `'POST /api/ontvangst/:id/weg'` | `ontvangst/ontvangst.mjs:204`, `ontvangst/ontvangst.mjs:214` |
