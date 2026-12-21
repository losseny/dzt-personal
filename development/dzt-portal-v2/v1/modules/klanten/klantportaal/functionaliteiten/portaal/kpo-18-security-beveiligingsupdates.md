# KPO-18 Security: de open beveiligingsupdates

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alleen lezen: de open beveiligingsupdates die bij de gedocumenteerde systemen van de klant horen, met de systemen, de uiterste datum en of DZT het onder Care inplant; anders een knop Ask DZT to do this die Create a ticket opent.
- **Stand in v1:** aan, achter de flag `klantportaal`; de pagina staat alleen in het menu als er updates zijn (`klantportaal/scherm.js:71`).
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#security` (`klantportaal/scherm.js:411-420`).
- **Routes, functie of taak:** `GET /api/mijn`, deel `beveiliging` via `voorKlant` uit `beveiliging/melding.mjs` (`klantportaal/routes.mjs:28`, `klantportaal/routes.mjs:384`).
- **Regels:** wat er in de lijst komt, bepaalt de module Beveiliging `[onbekend]` in deze module. Bij alleen offertes komt het veld niet mee (`klantportaal/routes.mjs:380-381`). De knop vult onderwerp change en een begintekst (`klantportaal/scherm.js:416`).
- **Gegevens:** via `beveiliging/melding.mjs`.
- **Toets:** geen toets gevonden in deze module.
- **Zekerheid:** `[gecontroleerd]` voor het scherm; de inhoud van de lijst `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `beveiligingVoorKlant` | `klantportaal/routes.mjs:28`, `klantportaal/routes.mjs:384` |
| `beveiliging` (scherm) | `klantportaal/scherm.js:411` |
