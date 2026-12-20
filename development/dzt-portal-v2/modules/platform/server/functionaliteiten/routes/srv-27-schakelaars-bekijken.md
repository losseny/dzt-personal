# SRV-27 Schakelaars bekijken

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet alle feature flags met hun stand en toelichting. Zetten kan niet via het scherm.
- **Stand in v1:** aan.
- **Wie:** alleen de eigenaar (`isFitEigenaar`), anders 403 (`server.mjs:681`).
- **Schermen:** Command, Instellingen › Schakelaars (`app.js:3131`, `app.js:3182`).
- **Routes, functie of taak:** `GET /api/schakelaars` (`server.mjs:680-683`).
- **Regels:** geeft `sleutel`, `aan` en `toelichting` van elke rij in `feature_flag`, gesorteerd op sleutel (`server.mjs:682`). Er is geen route om een vlag te zetten; het commentaar zegt dat zetten via npm op de server gaat (`server.mjs:679`).
- **Gegevens:** leest `feature_flag`.
- **Toets:** geen toets gevonden in de gelezen kopregels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/schakelaars'` | `server.mjs:680` |
| `schakelaarsTab` | `app.js:3131` |
