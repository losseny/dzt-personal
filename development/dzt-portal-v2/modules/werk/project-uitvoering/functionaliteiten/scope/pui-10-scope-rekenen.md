# PUI-10 De huidige scope en het verslag rekenen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal rekent de huidige scope zelf uit de invoer: baseline plus elke wijziging die niet vervallen is; wat nog op akkoord wacht staat apart.
- **Stand in v1:** aan; dezelfde som voor het verslag van de import en voor het scherm (`scope/scope.mjs:70-80`). `[gecontroleerd]`.
- **Wie:** geen eigen recht; zie PUI-08 en PUI-09.
- **Schermen:** de tegels en de kolommen Wijziging en Nu op `#project/<id>/scope` (`werk/scherm.js:3747-3791`).
- **Routes, functie of taak:** `huidig` (`scope/scope.mjs:71-80`), `VERVALLEN` en `isOpen` (`scope/scope.mjs:67-68`).
- **Regels:**
  - Vervallen is de status `rejected`, `cancelled`, `vervallen`, `afgewezen` of `withdrawn` (hoofdletters tellen niet) (`scope/scope.mjs:67`).
  - Open is alles wat niet `approved` en niet vervallen is; een open wijziging telt mee in het aantal en ook in `open` (`scope/scope.mjs:68`, `scope/scope.mjs:76-77`). Het commentaar zegt dat de sheet Pending ook meetelt (`scope/scope.mjs:65-66`).
  - Een wijziging op een product dat niet in de scope staat telt niet (`scope/scope.mjs:74`).
  - Het scherm toont een status als Akkoord, Wacht op akkoord, Vervallen of de tekst zelf (`werk/scherm.js:3780`).
- **Gegevens:** rekent op `scope_product` en `scope_wijziging`.
- **Toets:** `scope/toets.mjs` (de som puur, kopregel `scope/toets.mjs:1`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `huidig`, `VERVALLEN`, `isOpen` | `scope/scope.mjs:71`, `scope/scope.mjs:67`, `scope/scope.mjs:68` |
