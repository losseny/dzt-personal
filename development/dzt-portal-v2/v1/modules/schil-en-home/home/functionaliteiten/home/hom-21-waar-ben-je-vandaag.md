# HOM-21 Waar ben je vandaag: de eigen aanwezigheid zetten

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Vier knoppen (Kantoor, Thuis, Weg, Vrij) om de eigen stand voor vandaag te zetten, met een link naar het bord Wie is er.
- **Stand in v1:** aan (`portaal/portaal.js:1211-1230`). `[gecontroleerd]`.
- **Wie:** Wie `GET /api/aanwezigheid?kort=1` mag lezen; bij een fout blijft de kaart verborgen (`portaal/portaal.js:1215`, `portaal/portaal.js:1227-1228`).
- **Schermen:** Home, alle skins (`portaal/portaal.js:749`, `portaal/portaal.js:781`, `portaal/portaal.js:794`) en Team (`portaal/portaal.js:1447`).
- **Routes, functie of taak:** Geen eigen route. `GET /api/aanwezigheid?kort=1`, `POST /api/aanwezigheid` met `{ stand }`, `GET /api/agendakoppeling` (`portaal/portaal.js:1221`, `portaal/portaal.js:1227`).
- **Regels:** Nog een keer op de gekozen stand tikken haalt hem weg (`stand: null`, `portaal/portaal.js:1221`). Is de Google-koppeling ingericht en de eigen agenda niet gekoppeld en is er geen stand gezet, dan staat er een regel met een link naar Instellingen (`portaal/portaal.js:1223-1228`).
- **Gegevens:** Leest en schrijft via de route van de module Kantoorscherm.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `aanwezigKaart` | `portaal/portaal.js:1213` |
