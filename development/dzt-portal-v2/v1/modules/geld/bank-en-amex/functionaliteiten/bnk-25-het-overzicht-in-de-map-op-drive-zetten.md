# BNK-25 Het overzicht in de map op Drive zetten

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een klik van de eigenaar zet het portaal het Excel-overzicht van een periode in de jaarmap binnen de AMEX-map van de boekhouder op Google Drive. Staat het bestand er al, dan krijgt het de nieuwe inhoud.
- **Stand in v1:** aan; werkt alleen als de toestemming voor Drive is gezet (`amex/amex.mjs:470-471`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:465`).
- **Schermen:** AMEX, knop Zet in map (`naarFleur`, `sales/schermen.js:1198-1204`, `sales/schermen.js:1223`, `sales/schermen.js:1227`).
- **Routes, functie of taak:** `POST /api/amexfleur` (`amex/amex.mjs:464-478`); `zetInMap` (`amex/amex.mjs:334-358`).
- **Regels:**
  - `maand` verplicht; geen regels 404; nog in te delen 409 (`amex/amex.mjs:466-469`).
  - Het token komt uit `drive.mjs` met het geheim `DRIVE_GEHEIM` (`amex/amex.mjs:331`, `amex/amex.mjs:470`); zonder token 409 met de aanwijzing het sleutelscript te draaien (`amex/amex.mjs:471`).
  - De map komt uit `instelling` `amex_drive` als die een geldige id is, anders de vaste id in de code (`amex/amex.mjs:332-333`, `amex/amex.mjs:472-473`).
  - De jaarmap is het jaar van de laatste dag van de periode (`amex/amex.mjs:473`). Er moet precies één submap met dat jaartal zijn, anders 409; een map wordt nooit gemaakt (`amex/amex.mjs:342-343`).
  - Staat het bestand er meer dan eens, dan 409 (`amex/amex.mjs:344-345`). Staat het er één keer, dan nieuwe inhoud; anders een nieuw bestand (`amex/amex.mjs:347-354`).
  - Daarna teruglezen: de map en de grootte moeten kloppen, anders 502 (`amex/amex.mjs:355-356`). Elke aanroep naar Drive heeft 60 seconden (`amex/amex.mjs:337`).
  - Audit `amex.naar_fleur` met alleen de maand en of het bestand werd vervangen (`amex/amex.mjs:476`).
- **Gegevens:** leest `amex_transactie`, `instelling`; schrijft een bestand op Drive.
- **Toets:** `amex/toets.mjs:72-90` (nep-Drive), `amex/toets.mjs:141`.
- **Zekerheid:** `[gecontroleerd]`. `drive.mjs` en het sleutelscript `sleutel-drive-amex.mjs` zijn niet gelezen (module Geheimen en koppelingen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexfleur'`, `zetInMap` | `amex/amex.mjs:464`, `amex/amex.mjs:334` |
| `DRIVE_GEHEIM`, `AMEX_MAP` | `amex/amex.mjs:331`, `amex/amex.mjs:332` |
