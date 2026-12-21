# DEC-10 Bonnen in Mijn uren van Command

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Mijn uren van Command staan per dag de bonnen met omschrijving, bedrag, betaalwijze, het label concept of zonder bon en de stand van het akkoord. Met een knop Bon voegt de medewerker een bon toe; een tik op een bon opent het bonvenster zolang de week open is, anders het bestand.
- **Stand in v1:** doorgestuurd: op het portaal gaat `#uren` naar `/urenapp` (`app.js:121`, `app.js:389-390`); op `app.dztechnologies.dev` blijft het scherm bereikbaar zolang dat adres niet doorstuurt (`app.js:128-140`) `[gecontroleerd]`.
- **Wie:** zien met `decl.eigen` (eigen week) of `rit.overzicht` (week van een ander) (`app.js:672`); schrijven alleen in de eigen open week met `decl.eigen` (`app.js:690`).
- **Schermen:** Command `#uren`: knop Bon per dag (`app.js:811`), `bonBlok` per dag (`app.js:817`, `app.js:1898-1907`), in de rasterweergave het vak Reizen en bonnen deze week met een eigen knop Bon en datumkeuze (`app.js:825-830`); `bonVenster` (`app.js:1911-1955`). Het menu-item Uren staat er ook voor wie alleen `decl.eigen` heeft (`app.js:240`).
- **Routes, functie of taak:** `GET /api/declaraties` (DEC-01), `POST`, `PUT` en `DELETE /api/declaraties` (DEC-02 tot DEC-04), `GET /api/declaraties/:id/bon` (DEC-05).
- **Regels:**
  - Het venster: bestand, soort als keuzerondjes, omschrijving, bedrag, btw, betaald met (met de uitleg privé of zakelijk), project (actieve projecten, leeg is overhead) en toelichting (`app.js:1890-1893`, `app.js:1914-1949`).
  - De datum is niet later dan vandaag (`app.js:1917`); alleen bij een nieuwe bon uit het raster is hij te kiezen (`app.js:1942`).
  - Het scherm controleert bedrag en btw voor het versturen (`app.js:1930-1931`).
  - Een foto wordt in de browser verkleind tot een lange zijde van 1800 px als JPEG; een PDF gaat ongewijzigd tot 6 MB (`bonLezen`, `sales/schermen.js:43-54`, globaal geladen vóór `app.js`, `index.html:1880-1883`).
  - De tekst van de stand: auto en akkoord tonen akkoord, verder wacht op akkoord of afgewezen (`app.js:1897`, `app.js:1903`).
  - Een bon die nog in de wachtrij staat, is niet aan te klikken (`app.js:1904`, DEC-11).
- **Gegevens:** via de routes; zie DEC-01 tot DEC-05.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bonBlok`, `bonVenster`, `AKKOORD_BON` | `app.js:1898`, `app.js:1911`, `app.js:1897` |
| `SOORT_BON`, `BETAALD_BON` | `app.js:1886-1887` |
| `bonLezen` | `sales/schermen.js:43` |
| Doorsturen | `app.js:121`, `app.js:389` |
