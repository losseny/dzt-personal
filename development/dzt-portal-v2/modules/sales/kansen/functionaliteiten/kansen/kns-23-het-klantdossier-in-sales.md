# KNS-23 Het klantdossier in Sales

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per klant de open en gesloten kansen, het laatste contact uit de kansen, de eerstvolgende opvolging, een formulier Nieuwe kans, de projecten en de contactpersonen, met links naar de volledige klantkaart in Werk en naar de klant waar hij via loopt.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** lezen zie KNS-13; het formulier Nieuwe kans alleen bij `schrijven` (`salesapp/salesapp.js:647`).
- **Schermen:** DZT Sales, adres `#klant/<id>` (`salesapp/salesapp.js:632-672`).
- **Routes, functie of taak:** `GET /api/kansen?klant=<id>` (KNS-13) en `GET /api/werkklant/:id` van de module Werk voor de contactpersonen (`salesapp/salesapp.js:509`); Nieuwe kans via `POST /api/kansen` (KNS-15).
- **Regels:** open = Lead tot en met Negotiation (`salesapp/salesapp.js:120`, `salesapp/salesapp.js:637`). Het laatste contact is het grootste `laatsteContact` van de kansen (`salesapp/salesapp.js:638`). Een kans via een partner toont "via" of "eindklant" (`salesapp/salesapp.js:641`). Lukt de lezing van Werk niet, dan staat er een verwijzing naar de volledige klantkaart (`salesapp/salesapp.js:509`, `salesapp/salesapp.js:670`). In het formulier alleen actieve projecten (`salesapp/salesapp.js:646`).
- **Gegevens:** zie KNS-13; contactpersonen via Werk.
- **Toets:** geen toets gevonden voor het scherm.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantDossierBlok` | `salesapp/salesapp.js:632` |
