# URN-43 Instellingen in de Uren-app

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met de drie meldingen per toestel (URN-40) en het eigen vertrekadres.
- **Stand in v1:** aan; geen flag voor het scherm (`urenapp/urenapp.js:651-662`). `[gecontroleerd]`.
- **Wie:** `uur.eigen` (het scherm is anders verborgen, `urenapp/urenapp.js:1715`); het vertrekadres met `rit.eigen` (`urenapp/urenapp.js:652`).
- **Schermen:** Uren-app, scherm Instellingen (`toonInstellingen`, `urenapp/urenapp.js:651-662`; `vertrekVenster`, `urenapp/urenapp.js:682-692`).
- **Routes, functie of taak:** `GET /api/urenpush`; `GET` en `PUT /api/mijnvertrekadres` (module Ritten).
- **Regels:** op Mijn week staat één keer de vraag om het vertrekpunt te zetten, met Later onthouden op het toestel (`urenapp/urenapp.js:638-641`).
- **Gegevens:** via de genoemde routes.
- **Toets:** `urenapp/toets.mjs:846`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonInstellingen`, `vertrekVenster` | `urenapp/urenapp.js:651`, `urenapp/urenapp.js:682` |
