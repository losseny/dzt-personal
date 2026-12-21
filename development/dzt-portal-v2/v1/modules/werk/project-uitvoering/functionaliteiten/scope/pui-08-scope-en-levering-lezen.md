# PUI-08 Scope en levering lezen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het team ziet per project wat er geleverd moet worden in aantallen (baseline, wijzigingen, nu, spares) en per product wat verzonden, op voorraad en nog te leveren is, met het wijzigingsregister.
- **Stand in v1:** aan; geen vlag in de route (`scope/scope.mjs:170-175`). Het vak staat er alleen als het project producten in de scope heeft (`werk/scherm.js:3736`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, geen stagiair of partner (`scope/scope.mjs:171`). De route controleert niet op het agent-account of de vlag `werk`.
- **Schermen:** vak `scopeBlok` op de projectpagina (`werk/scherm.js:3733-3745`, getoond op `werk/scherm.js:2247`); pagina `#project/<id>/scope` (`scopePagina`, `werk/scherm.js:3747-3791`, router `werk/scherm.js:5004`) met zoeken, het filter Alleen wat nog geleverd moet worden en het wijzigingsregister (`werk/scherm.js:3781`).
- **Routes, functie of taak:** `GET /api/projectscope/:id` (`scope/scope.mjs:170-175`); `scopeOverzicht` (`scope/scope.mjs:144-165`).
- **Regels:**
  - Nooit een bedrag: de route leest geen prijskolommen (`scope/scope.mjs:146-149`, commentaar `scope/scope.mjs:9-10`).
  - Nodig is aantal plus reserve; nog te leveren is nodig min verzonden min voorraad, niet onder nul; het gewicht in kg rekent met nodig (`scope/scope.mjs:153-157`).
  - Totalen: producten, nodig, verzonden, voorraad, nog en het aantal open wijzigingen (`scope/scope.mjs:162-163`).
  - De laatste import met bestandsnaam en tijd staat erbij (`scope/scope.mjs:150`, `werk/scherm.js:3789`).
  - Een onbekend project geeft 404 (`scope/scope.mjs:172-173`).
- **Gegevens:** leest `scope_product`, `scope_wijziging`, `scope_levering`, `scope_import`, `project`, `klant`.
- **Toets:** `scope/toets.mjs` (route tegen de toetsdatabase, kopregel `scope/toets.mjs:1`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectscope/:id'`, `scopeOverzicht` | `scope/scope.mjs:170`, `scope/scope.mjs:144` |
| `scopeBlok`, `scopePagina` | `werk/scherm.js:3733`, `werk/scherm.js:3747` |
