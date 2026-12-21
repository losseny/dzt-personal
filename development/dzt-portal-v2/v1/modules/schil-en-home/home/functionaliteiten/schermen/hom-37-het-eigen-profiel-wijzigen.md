# HOM-37 Het eigen profiel wijzigen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De gebruiker vult functie, zakelijk telefoonnummer, een tekst over zichzelf en specialismen in, kiest of verwijdert een foto en ziet de stand van dit toestel.
- **Stand in v1:** aan (`portaal/portaal.js:1300-1351`). `[gecontroleerd]`.
- **Wie:** Iedereen die `#profiel` opent en voor wie `GET /api/profiel` lukt.
- **Schermen:** `/#profiel`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/profiel`, `PUT /api/profiel`, `POST /api/profielfoto`, `DELETE /api/profielfoto` (`portaal/portaal.js:1302`, `portaal/portaal.js:1314`, `portaal/portaal.js:1320`, `portaal/portaal.js:1348`).
- **Regels:** Naam en e-mail zijn niet te wijzigen (`portaal/portaal.js:1326`). Velden: functie 80 tekens, telefoon 30, over mij 400, specialismen 260 tekens gescheiden door komma's (`portaal/portaal.js:1306`, `portaal/portaal.js:1327-1330`). De foto wordt in de browser vierkant gesneden op 256 pixels en als JPEG verstuurd; alleen JPEG, PNG of WebP tot 25 MB (`portaal/portaal.js:1283-1292`). Na opslaan gaat het event `dzt-profiel` uit (`portaal/portaal.js:1201`, `portaal/portaal.js:1322`). De kaart Dit toestel toont of de app op het beginscherm staat, of de opslag vast is en hoeveel er in gebruik is (`portaal/portaal.js:1335-1344`). De kaart voor meldingen staat eronder (HOM-22).
- **Gegevens:** Leest en schrijft via de routes van de module Profiel.
- **Toets:** `portaal/toets.mjs` dekt dat Profiel alleen op het portaal bestaat (kop op regel 47).
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mijnProfiel`, `verklein`, `kop` | `portaal/portaal.js:1300`, `portaal/portaal.js:1283`, `portaal/portaal.js:1295` |
