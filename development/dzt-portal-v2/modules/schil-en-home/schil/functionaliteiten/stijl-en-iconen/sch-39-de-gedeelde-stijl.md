# SCH-39 De gedeelde stijl van alle schermen (`dzt-app.css`)

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één stijlbestand voor de schermen van het portaal: kleuren en maten als variabelen, knoppen, velden, kaarten, de kop, de tabbalk, de zijbalk, het venster op de computer en de onderdelen die `dzt-schil.js` tekent.
- **Stand in v1:** aan; geen flag. Statisch op elk adres, zonder aanmelding (`server.mjs:1204`, `server.mjs:1326`). `[gecontroleerd]`.
- **Wie:** iedereen; het bestand staat ook in de lijsten van de partner, marketing, de klant en het kantoorscherm (`server.mjs:345`, `server.mjs:351`, `server.mjs:361`, `server.mjs:366`).
- **Schermen:** gekoppeld in 25 HTML-bestanden van de repo (telling met zoeken op `dzt-app.css`), waaronder `index.html`, `portaal/portaal.html`, `werk/werk.html`, `urenapp/urenapp.html`, `learning.html`, `login.html` en `klantportaal/mijn.html`.
- **Routes, functie of taak:** statisch `GET /dzt-app.css` (`server.mjs:1204`), geserveerd door `schil` met een `etag` en `cache-control: private, no-cache` (`server.mjs:1283-1288`).
- **Regels:** bijna alles staat in `@layer dzt`, zodat een regel in de eigen stijl van een app wint (`dzt-app.css:7`, `dzt-app.css:16`). Buiten de laag staan de lichte stand en Rustig, zodat die juist van alles winnen (`dzt-app.css:635-683`). De onderdelen: variabelen (`dzt-app.css:17-32`), donker (`dzt-app.css:33-34`), afdrukken blijft licht (`dzt-app.css:40-43`), basis (`dzt-app.css:45`), toegankelijkheid met minder beweging (`dzt-app.css:55-59`), knoppen (`dzt-app.css:61`), velden (`dzt-app.css:78`), vlakken (`dzt-app.css:98`), de schil met kop en tabbalk (`dzt-app.css:125`), het venster op de computer vanaf 1081 px (`dzt-app.css:156-157`), het inklapbare menu (`dzt-app.css:180-183`), overzicht en beleving (`dzt-app.css:206`), het portaalmenu (`dzt-app.css:383`), het zoekvenster (`dzt-app.css:432`), het sectiemenu (`dzt-app.css:609-615`), de offline balk (`dzt-app.css:632-633`) en de check-in (`dzt-app.css:685`). Het lettertype Poppins komt via `/fonts/` (`dzt-app.css:10-13`). Het bestand is een vaste kopie van `app/dzt-app.css` uit de repo `dzt-style`; de sha256 staat in `huisstijl/bron.json:28-30` en de toets faalt als hij afwijkt (SCH-50). Het commentaar zegt dat PDF's en mail dit bestand nooit gebruiken (`dzt-app.css:8`).
- **Gegevens:** geen.
- **Toets:** `huisstijl/toets.mjs:22` (gelijk aan de bron); `portaal/toets.mjs:122` (de lichte stand); `sales/toets.mjs:108` (klassen); `kantoorscherm/toets.mjs:214` en `marketing/toets.mjs:101` (bereikbaar).
- **Zekerheid:** `[gecontroleerd]` voor de opbouw en het serveren; het bestand is gelezen op de koppen van de onderdelen en op de regels 1-33, 125-137, 156-160 en 609-660, niet regel voor regel.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `@layer dzt` | `dzt-app.css:16` |
| de variabelen in `:root` | `dzt-app.css:18` |
| `:root[data-licht]`, `:root[data-rustig]` | `dzt-app.css:640`, `dzt-app.css:659` |
| `STATISCH`, `schil` | `server.mjs:1204`, `server.mjs:1283` |
