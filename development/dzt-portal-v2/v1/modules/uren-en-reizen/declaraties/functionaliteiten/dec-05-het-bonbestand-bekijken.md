# DEC-05 Het bonbestand bekijken

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de foto of PDF van een bon openen in een nieuw tabblad.
- **Stand in v1:** aan; geen flag (`declaraties.mjs:151-156`).
- **Wie:** de eigen bon met `decl.eigen`; die van een ander met `rit.overzicht`; anders 404 (`declaraties.mjs:153`).
- **Schermen:** de bonknop als de week niet open is en de link Huidige bon bekijken, in Command (`app.js:1905`, `app.js:1944`) en de Uren-app (`urenapp/urenapp.js:262`, `urenapp/urenapp.js:275`); de link bekijk in Ritten en bonnen en Bonnen: akkoord (`ritten/schermen.js:141`, `ritten/schermen.js:161`).
- **Routes, functie of taak:** `GET /api/declaraties/:id/bon` (`declaraties.mjs:151`).
- **Regels:**
  - Geen bestand: 404 "geen bon" (`declaraties.mjs:154`).
  - De bestandsnaam is `bon-<id>` met `.pdf`, `.png` of `.jpg` (`declaraties.mjs:155`).
- **Gegevens:** leest `declaratie.bon`, `bon_type`.
- **Toets:** `toets.mjs:2157-2159`.
- **Zekerheid:** `[gecontroleerd]`. Hoe de server het antwoord `{ bestand, type, naam }` als bestand teruggeeft, staat in `server.mjs` en is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/declaraties/:id/bon` | `declaraties.mjs:151-156` |
