# HOM-16 Een zaak uit Open als blad, met Al gedaan en Later

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een zaak uit Open opent in het portaal als blad met de titel, de zin, de stand, een knop naar Gmail en een link naar Command. Al gedaan en Later staan op het blad en op de regel zelf.
- **Stand in v1:** aan (`portaal/portaal.js:1024-1043`, `portaal/portaal.js:1163-1168`). `[gecontroleerd]`.
- **Wie:** De eigenaar: de zaken komen uit `GET /api/open`, dat Home alleen voor hem leest (`portaal/portaal.js:252`, `portaal/portaal.js:265`).
- **Schermen:** Home: de kaart Volgende, de lijst Vandaag te doen en de links bij een concept (`portaal/portaal.js:308`, `portaal/portaal.js:389`, `portaal/portaal.js:2056`).
- **Routes, functie of taak:** Geen eigen route. Later: `POST /api/open` met `{ rust }` (`portaal/portaal.js:1115`). Al gedaan: `POST /api/open` met `{ laat }`, of per actie `POST /api/ketens` met `afvinken`, `POST /api/v1/threads/:id/done`, `POST /api/todo` met `actie: 'klaar'` (`portaal/portaal.js:1123-1129`).
- **Regels:** Al gedaan staat er alleen als de zaak een veeg met acties of `laat` heeft (`portaal/portaal.js:1038`, `portaal/portaal.js:1165`). Later op het blad alleen met een id (`portaal/portaal.js:1039`). De knop naar Gmail staat er alleen met een Gmail-id (`portaal/portaal.js:1028`, `portaal/portaal.js:1035`). Geeft de mailroute `done: false` terug, dan telt de actie als mislukt met de tekst dat er een nieuw bericht kwam (`portaal/portaal.js:1127-1128`). Een fout bij de todo wordt genegeerd als de mail ook op klaar ging (`portaal/portaal.js:1129`). Beide acties lopen via de weg-rij (HOM-15).
- **Gegevens:** Schrijft via de routes van Open, Ketens, de mailmodule en de todo's.
- **Toets:** `portaal/toets.mjs:574`.
- **Zekerheid:** `[gecontroleerd]`; de routes zelf zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zaakBlad` | `portaal/portaal.js:1024` |
| `later`, `alGedaan`, `zaakActies` | `portaal/portaal.js:1114`, `portaal/portaal.js:1118`, `portaal/portaal.js:1163` |
