# PAY-05 Bonnen tonen zonder ze te tellen

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het eigen overzicht van de medewerker toont zijn privé voorgeschoten bonnen van de periode met hun stand. Ze tellen niet
  mee in de payroll; ze gaan via de declaratiebundel.
- **Stand in v1:** aan sinds 27 november 2026 (`payroll/payroll.mjs:15-16`, `payroll/payroll.mjs:178-181`).
- **Wie:** de medewerkers uit PAY-02.
- **Schermen:** geen scherm; de tabel "Bonnen (zelf voorgeschoten)" in de PDF van PAY-08 (`payroll/payroll.mjs:134-136`).
- **Routes, functie of taak:** de query op `declaratie` (`payroll/payroll.mjs:179-180`); `BON_STAND` (`payroll/payroll.mjs:33`).
- **Regels:**
  - Alleen bonnen met `betaald = 'prive'`, geen concept, in de periode (`payroll/payroll.mjs:180`).
  - De bonnen gaan niet in `reisSom` (`payroll/payroll.mjs:181`). Het commentaar noemt de reden: anders kreeg een medewerker ze twee
    keer (`payroll/payroll.mjs:15-16`).
  - De stand komt uit `declaratie.akkoord`: `auto` en `akkoord` worden "akkoord", `wacht` wordt "wacht op akkoord", `afgewezen`
    "afgewezen", leeg "nog niet beoordeeld" (`payroll/payroll.mjs:33`, `payroll/payroll.mjs:135`).
  - De mail aan het salarisbureau en de mail aan de medewerker zeggen dat de bonnen apart komen met de declaratiebundel
    (`payroll/payroll.mjs:91`, `payroll/payroll.mjs:98`); de PDF van de medewerker ook (`payroll/payroll.mjs:136`).
- **Gegevens:** leest `declaratie`.
- **Toets:** `payroll/payroll.mjs:333` (de stand in de PDF); `declaraties/toets.mjs:161-172` (bonnen tellen niet mee bij het
  salarisbureau).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De query op de bonnen | `payroll/payroll.mjs:178-180` |
| `BON_STAND` | `payroll/payroll.mjs:33` |
| De bundel die de bonnen wel stuurt | `declaraties/bundel.mjs` (module Declaraties) |
