# PAY-04 Reiskosten uit de ritten

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per medewerker rekent het systeem de reiskosten over de periode uit zijn ritten: km maal het km-tarief van die dag per rit
  plus wat hij op een rit privé voorschoot.
- **Stand in v1:** aan (`payroll/payroll.mjs:65-78`, `payroll/payroll.mjs:176-181`).
- **Wie:** de medewerkers uit PAY-02.
- **Schermen:** geen scherm; de uitkomst staat in PAY-07 en PAY-08.
- **Routes, functie of taak:** functie `reisSom` (`payroll/payroll.mjs:65-78`); de query op de ritten (`payroll/payroll.mjs:176-177`).
- **Regels:**
  - Het tarief per rit komt uit `TARIEF_OP` van Ritten: het laatste tarief voor dat vervoer dat geldig is op de datum van de rit
    (`payroll/payroll.mjs:176`, `ritten.mjs:144`). Het bedrag per rit komt uit `kmBedrag` (`payroll/payroll.mjs:70`); het commentaar
    noemt afronden op hele centen (`payroll/payroll.mjs:13-14`), `kmBedrag` zelf is niet gelezen `[onbekend]`.
  - Km zonder tarief met vervoer `eigen_auto`, `zaak_auto` of `anders` tellen apart als `zonder_tarief_hm` en krijgen geen vergoeding
    (`ZONDER_TARIEF`, `payroll/payroll.mjs:34`, `payroll/payroll.mjs:71`).
  - Kosten van een rit tellen als voorgeschoten als `betaald = 'prive'` (`payroll/payroll.mjs:73`).
  - De functie telt ook bonnen op als die worden meegegeven (`payroll/payroll.mjs:75`); de ronde geeft een lege lijst mee
    (`payroll/payroll.mjs:181`), zie PAY-05.
  - Totaal te vergoeden = km-vergoeding plus voorgeschoten (`payroll/payroll.mjs:76`). Bedragen zijn `BigInt` in centen
    (`payroll/payroll.mjs:66`).
  - Km staan in hectometers en worden getoond met één decimaal en een komma (`km`, `payroll/payroll.mjs:51`).
- **Gegevens:** leest `rit`, `rit_tarief` (via `TARIEF_OP`).
- **Toets:** `payroll/payroll.mjs:311-318`.
- **Zekerheid:** `[gecontroleerd]` voor `payroll/payroll.mjs`; `kmBedrag` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reisSom`, `ZONDER_TARIEF` | `payroll/payroll.mjs:65`, `payroll/payroll.mjs:34` |
| De ritten van de periode | `payroll/payroll.mjs:176-177` |
| `kmBedrag`, `TARIEF_OP` | `ritten.mjs:144` (`kmBedrag` niet opgezocht) |
