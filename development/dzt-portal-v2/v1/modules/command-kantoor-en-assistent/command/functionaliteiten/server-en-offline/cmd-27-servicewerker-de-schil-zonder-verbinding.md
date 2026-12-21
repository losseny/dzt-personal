# CMD-27 Servicewerker: de schil zonder verbinding

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de servicewerker bewaart de pagina en haar scripts, zodat Command ook zonder verbinding opent. Netwerk eerst; de cache alleen
  als terugval. `/api/` gaat nooit via de cache.
- **Stand in v1:** aan op app.; op het portaal registreert Command hem niet (`app.js:6466`).
- **Wie:** iedereen.
- **Schermen:** geen.
- **Routes, functie of taak:** `sw.js` (`GET /sw.js`, `server.mjs:1202`); registratie `app.js:6466` en bij het aanzetten van push
  (`app.js:4295`).
- **Regels:**
  - De cache heet `dzt-schil-18`; bij installeren gaan de paden van `VOORAF` erin (`sw.js:11-17`); bij activeren gaan oudere
    `dzt-schil-*` weg en staat navigation preload aan (`sw.js:18-23`).
  - Alleen `/` krijgt een klok: na 3000 ms zonder antwoord, of bij een 5xx, de bewaarde pagina (`sw.js:73-84`).
  - Kwam de pagina uit de cache, dan komen haar scripts ook uit de cache en wordt een late verse pagina niet bewaard (één bron per
    pagina) (`sw.js:24-26`, `sw.js:53-71`).
  - Elke andere navigatie (inlogpagina, `/auth/`, `/api/agendaterug`, PDF's, CSV's) gaat één keer naar het netwerk via de preload;
    alleen `/` met een query valt zonder netwerk terug op de schil (`sw.js:39-50`).
  - Niet bewaard: een omleiding, een 401, iets wat niet `basic` is (`sw.js:58-62`); `sw.js` zelf en andere origins nooit (`sw.js:51`).
- **Gegevens:** Cache Storage `dzt-schil-18`; in het geheugen de set `uitCache` (`sw.js:26`).
- **Toets:** `toets.mjs:2569-2617` (nagebootste werker: netwerk eerst, de klok van 3 s, één bron per pagina, één navigatie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SCHIL`, `VOORAF` | `sw.js:11-12` |
| `install`, `activate` | `sw.js:14-23` |
| `fetch` | `sw.js:27-85` |
