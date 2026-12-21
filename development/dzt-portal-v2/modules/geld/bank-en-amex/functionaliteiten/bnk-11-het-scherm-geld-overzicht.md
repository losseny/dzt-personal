# BNK-11 Het scherm Geld (Overzicht)

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het hoofdscherm van Geld: tegels voor verkoop, inkoop, de laatste AMEX-periode en het banksaldo, daaronder een lijst Te doen met een link naar de plek waar je het afhandelt.
- **Stand in v1:** aan (`sales/schermen.js:1045-1071`). In het menu `/sales#geld` onder Bedrijf, voor wie Command heeft (`dzt-schil.js:673`). Command stuurt `#geld` op het portaal door naar `/sales#geld` (`app.js:114-118`).
- **Wie:** `geld.lezen`; zonder dat recht gaat het scherm naar `#facturen` (`sales/schermen.js:1046`).
- **Schermen:** `/sales#geld` (`sales/sales.js:148`, `sales/sales.js:155`); de tabs Overzicht, Verkoop, Inkoop, AMEX en Analyse (`geldTabs`, `sales/schermen.js:995-998`).
- **Routes, functie of taak:** `toonGeld`, `teDoenKaart` (`sales/schermen.js:1045`, `sales/schermen.js:1081`). Leest `GET /api/geld` en `GET /api/amexperioden` van deze module en `GET /api/factureerbaar`, `GET /api/care`, `GET /api/inkoop`, `GET /api/facturen`, `GET /api/facturenharvest` en `GET /api/povoorstellen` van andere modules (`sales/schermen.js:1047-1050`).
- **Regels:**
  - Tegels: Verkoop te ontvangen, Inkoop te betalen, AMEX van de nieuwste periode (zakelijk en hoeveel nog in te delen), Bank (som van de saldi per rekening) (`sales/schermen.js:1056-1057`, `sales/schermen.js:1065-1069`).
  - Te doen: ingediende weken (met `uur.goedkeuren`), declaraties zonder bon, projecten met werk om te factureren, Care-contracten, conceptfacturen, vervallen facturen, betalingsvoorstellen, uitgaven nog in te delen, factuurvoorstellen uit een PO, vervallen inkoopfacturen en AMEX-perioden met open regels (`sales/schermen.js:1060-1062`, `sales/schermen.js:1084-1093`). Niets te doen geeft "Niets te doen." (`sales/schermen.js:1070`).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]` op de code; het scherm is niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonGeld`, `teDoenKaart`, `geldTabs` | `sales/schermen.js:1045`, `sales/schermen.js:1081`, `sales/schermen.js:995` |
| menu | `dzt-schil.js:673` |
