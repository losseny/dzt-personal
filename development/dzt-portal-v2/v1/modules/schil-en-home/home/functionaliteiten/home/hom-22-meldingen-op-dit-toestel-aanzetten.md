# HOM-22 Meldingen op dit toestel aanzetten

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Eén knop die toestemming vraagt, het toestel abonneert en het aanzet voor de soorten `uren`, `werk` en `seizoen`. Op een iPhone of iPad buiten het beginscherm staat er een stappenplan.
- **Stand in v1:** aan (`portaal/portaal.js:1203-1280`). `[gecontroleerd]`.
- **Wie:** Wie `GET /api/urenpush` mag lezen; anders geen kaart (`portaal/portaal.js:1240`).
- **Schermen:** Home (alleen als er op dit toestel nog niets aan staat) en Profiel (`portaal/portaal.js:782`, `portaal/portaal.js:794`, `portaal/portaal.js:1336`).
- **Routes, functie of taak:** Geen eigen route. `GET /api/urenpush`, `POST /api/urenpush` per soort; registreert `/uren-sw.js` met scope `/urenapp` (`portaal/portaal.js:1240-1242`, `portaal/portaal.js:1268`).
- **Regels:** Zonder sleutel van de server geen kaart (`portaal/portaal.js:1241`). Staat dit toestel al aan, dan op Home niets en in Profiel één regel (`portaal/portaal.js:1244-1247`). Later verbergt de kaart op Home 14 dagen via `localStorage` (`portaal/portaal.js:1234-1235`, `portaal/portaal.js:1249`). De toestemming wordt in de klik gevraagd (`portaal/portaal.js:1259`). De server mag een soort weigeren; neemt hij geen enkele soort aan, dan is het mislukt (`portaal/portaal.js:1268-1269`). De naam van het toestel wordt afgeleid uit de user agent (`portaal/portaal.js:1266`). Uitzetten per soort kan niet hier (`portaal/portaal.js:1246`).
- **Gegevens:** Schrijft via `/api/urenpush` (module Uren); op het toestel de sleutel `dzt-meldingen-later`.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meldingKaart`, `SOORTEN` | `portaal/portaal.js:1232`, `portaal/portaal.js:1210` |
