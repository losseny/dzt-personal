# SCH-33 Het scherm delen met een link die het inloggen overleeft

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een deelknop in de kopbalk deelt het scherm waar de gebruiker is: op de telefoon via het deelmenu van het toestel, op de computer gaat de link naar het klembord. De link zet het scherm in `?naar=` zodat het na het inloggen weer achter de `#` komt.
- **Stand in v1:** aan; geen flag. `dztDeel`, `dztDeelLink` en het terugzetten van `?naar=` lopen op elke pagina met `dzt-schil.js` (`dzt-schil.js:612-623`); de deelknop in de kopbalk bestaat alleen op het portaal (`dzt-schil.js:973-978`). `[gecontroleerd]`.
- **Wie:** iedereen; wie de link opent moet zelf toegang hebben.
- **Schermen:** `header.kop` en `.appbar` (of daarin `.ov-rechts`) van elke schil op het portaal (`dzt-schil.js:1285-1288`); op Home zonder hash is de knop verborgen (`dzt-schil.js:977`).
- **Routes, functie of taak:** geen route. `window.dztDeelLink` (`dzt-schil.js:612`), `window.dztDeel` (`dzt-schil.js:613-616`), het blok dat `?naar=` terugzet (`dzt-schil.js:617-623`), `deel` en `deelKnop` (`dzt-schil.js:971-978`).
- **Regels:** de link is het adres zonder hash met `?naar=<hash>` (`dzt-schil.js:612`). Het deelmenu wordt gebruikt als de browser het heeft en het toestel geen muis heeft; anders gaat de link naar het klembord; lukt dat niet, dan staat hij in de melding (`dzt-schil.js:614-615`). Bij het openen wordt `naar` uit het adres gehaald en als hash gezet, tenzij er al een hash is (`dzt-schil.js:618-622`). De titel is de titel van de pagina zonder het deel vanaf `· DZT` (`dzt-schil.js:971`). Op een offertescherm (`#offerte/<nummer>`) deelt de knop de link van de webpagina van die offerte als die op het scherm staat (`dzt-schil.js:972`).
- **Gegevens:** geen; er wordt niets verstuurd of opgeslagen (`dzt-schil.js:611`).
- **Toets:** `portaal/toets.mjs:54`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztDeelLink`, `window.dztDeel` | `dzt-schil.js:612`, `dzt-schil.js:613` |
| het terugzetten van `?naar=` | `dzt-schil.js:617` |
| `deel`, `deelKnop` | `dzt-schil.js:971`, `dzt-schil.js:973` |
