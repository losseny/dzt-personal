# BNK-12 Het scherm Analyse

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm met de bank: hoe actueel de bronnen zijn, saldo per rekening, betalingen herkennen, de tabel per maand, uitgaven per categorie, nog in te delen, de grootste uitgaven en het inlezen van een afschrift.
- **Stand in v1:** aan (`sales/schermen.js:1000-1042`).
- **Wie:** de tab staat er alleen met `geld.lezen` (`sales/schermen.js:997`). `toonAnalyse` zelf controleert het recht niet; zonder recht geeft `GET /api/geld` een 403 (`bank.mjs:214`). Inlezen alleen met `bank.import` (`sales/schermen.js:1006`).
- **Schermen:** `/sales#analyse` (`sales/sales.js:148`).
- **Routes, functie of taak:** `toonAnalyse` (`sales/schermen.js:1000`), `perCategorieKaart` (`sales/schermen.js:1100`), `indelenKaart` (`sales/schermen.js:1234`). Leest `GET /api/geld`, `GET /api/geldcategorieen`, `GET /api/geldindelen` (`sales/schermen.js:1001`); schrijft via BNK-01, BNK-04 en BNK-09.
- **Regels:**
  - Bronregel: bank en AMEX bijgewerkt tot en met; hoeveel afschriften niet sluiten (`sales/schermen.js:1004-1005`).
  - Uitleg dat er geen winst of volledig saldo is en dat AMEX-uitgaven en de AMEX-afrekening dezelfde kosten zijn (`sales/schermen.js:1022`).
  - Saldo per rekening met "sluit niet" (`sales/schermen.js:1023-1024`); Betalingen herkennen (`sales/schermen.js:1025-1029`); Per maand (`sales/schermen.js:1030-1034`); Uitgaven per categorie (`sales/schermen.js:1100-1108`); Nog in te delen (`sales/schermen.js:1036`); Grootste uitgaven via de bank in 90 dagen (`sales/schermen.js:1037-1038`); Bankafschrift inlezen (`sales/schermen.js:1039-1041`).
  - Het invoerveld neemt `.xml`, `.txt` en `.tab` aan (`sales/schermen.js:1006`); de uitleg noemt alleen CAMT.053 (`sales/schermen.js:1040`).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]` op de code; het scherm is niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonAnalyse`, `perCategorieKaart`, `indelenKaart` | `sales/schermen.js:1000`, `sales/schermen.js:1100`, `sales/schermen.js:1234` |
