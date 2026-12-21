# HOM-50 Concepten in Gmail versturen, aanpassen, verwijderen en herstellen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De eigenaar ziet zijn concepten in Gmail en kan er een versturen, aanpassen of verwijderen. Een verwijderd concept is terug te zetten.
- **Stand in v1:** aan (`portaal/portaal.js:1982-2060`, `portaal/portaal.js:2113-2122`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft; de server meldt per actie of het mag in de velden `verstuur` en `verwijder` (`portaal/portaal.js:2019-2020`, `portaal/portaal.js:2030-2031`).
- **Schermen:** `/#concepten`.
- **Routes, functie of taak:** Geen eigen route. `POST /api/v1/concepten/:id/verstuur`, `POST /api/v1/concepten/:id/verwijder`, `POST /api/v1/concepten/:id/herstel`, `POST /api/v1/concepten/herschrijf`, `POST /api/v1/concepten/bewaar`, `POST /api/agendakoppeling` met `soort: 'verstuur'` voor de toestemming (`portaal/portaal.js:1992`, `portaal/portaal.js:2007`, `portaal/portaal.js:2042`, `portaal/portaal.js:2047`, `portaal/portaal.js:2120`).
- **Regels:** Versturen en verwijderen vragen een bevestiging met ontvanger en onderwerp, tellen daarna 10 seconden af met Ongedaan en sturen pas dan één verzoek met een eigen sleutel (`portaal/portaal.js:1994-2003`, `portaal/portaal.js:2024-2026`, `portaal/portaal.js:2032-2033`). Een onduidelijke uitkomst wordt als onbekend getoond; het scherm probeert het niet opnieuw (`portaal/portaal.js:2008-2014`). Versturen wordt in het scherm geweigerd zonder ontvanger, bij een adres dat als tweeling is gemarkeerd, zonder toestemming of als de server een andere stand dan `ok` meldt (`portaal/portaal.js:2019-2022`). Antwoordde de eigenaar al zelf in het gesprek, dan moet hij Toch versturen kiezen (`portaal/portaal.js:2018`). Aanpassen staat er niet bij een privéconcept (`portaal/portaal.js:2058`). De teksten bij een weigering staan in `STUUR_NEE`; daarin staan een maximum van 40 per dag en een herstelkopie van 30 dagen als tekst (`portaal/portaal.js:1962-1970`). Meldt de route dat de lijst niet volledig is, dan staat er dat het de eerste 60 zijn (`portaal/portaal.js:2116`).
- **Gegevens:** Leest en schrijft via de mailmodule.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)). Het maximum per dag en de bewaartermijn worden door de server afgedwongen en zijn daar niet nagekeken.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `conceptKaart`, `telAf`, `doe`, `verstuur`, `verwijder`, `pas` | `portaal/portaal.js:1982`, `portaal/portaal.js:1994`, `portaal/portaal.js:2004`, `portaal/portaal.js:2016`, `portaal/portaal.js:2028`, `portaal/portaal.js:2035` |
| `STUUR_NEE`, `adresTweeling`, `adresNieuw` | `portaal/portaal.js:1962`, `portaal/portaal.js:1972-1973` |
