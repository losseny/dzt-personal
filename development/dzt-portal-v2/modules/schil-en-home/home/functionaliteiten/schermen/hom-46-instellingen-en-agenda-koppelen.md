# HOM-46 Instellingen en de eigen agenda koppelen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Eén scherm met ingangen naar wat de gebruiker zelf instelt. Daarbij een kaart om de eigen Google-agenda te koppelen, automatisch overnemen aan of uit te zetten en te ontkoppelen. De eigenaar ziet ook ingangen naar instellingen in Command.
- **Stand in v1:** aan (`portaal/portaal.js:1865-1944`). `[gecontroleerd]`.
- **Wie:** Iedereen opent `#instellingen`; de agendakaart alleen met `uur.eigen` (`portaal/portaal.js:1893`); de ingangen naar Command alleen met `ik.command` (`portaal/portaal.js:1900-1902`).
- **Schermen:** `/#instellingen`; ook `/#instellingen/agendagekoppeld` of `/#instellingen/agendafout~<reden>` na de terugkeer van Google (`portaal/portaal.js:1890-1892`).
- **Routes, functie of taak:** Geen eigen route. `GET /api/agendakoppeling`, `POST /api/agendakoppeling` met `actie` `start`, `auto` of `los` (`portaal/portaal.js:1867`, `portaal/portaal.js:1873-1884`).
- **Regels:** Na de terugkeer van Google meldt het scherm de uitkomst en maakt het adres weer kaal (`portaal/portaal.js:1890-1892`). Een 403 of 404 op de koppeling geeft geen kaart; een andere fout geeft een foutstaat met Opnieuw (`portaal/portaal.js:1867-1870`). Is de koppeling niet ingericht, dan staat dat er (`portaal/portaal.js:1877`). Mislukt het zetten van het vinkje, dan gaat het terug naar de oude stand (`portaal/portaal.js:1874`). Profiel staat er voor het team; Meldingen en vertrekadres voor wie geen partner, marketing of klant is (`portaal/portaal.js:1896-1899`).
- **Gegevens:** Leest en schrijft via de agendaroute van de module Uren.
- **Toets:** `portaal/toets.mjs` dekt dat de koppelroute op het portaal open is en de terugkeer dicht (kop op regel 44).
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `instellingenScherm`, `agendaKaart` | `portaal/portaal.js:1887`, `portaal/portaal.js:1865` |
