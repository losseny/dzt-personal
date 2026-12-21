# IDT-12 Geen actief account: Geen toegang en opruimen op het toestel

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie wel is aangemeld maar geen actief account heeft, krijgt de pagina Geen toegang. Die pagina haalt weg wat er van de server op het toestel bewaard was. Wat nog wachtte om verstuurd te worden blijft staan.
- **Stand in v1:** aan (`server.mjs:1499-1510`).
- **Wie:** wie is aangemeld zonder actief account (uitgezet of een onbekend adres).
- **Schermen:** de pagina Geen toegang (in `server.mjs:1505-1507`, met een naam in de tekst, niet overgenomen); geen eigen bestand.
- **Routes, functie of taak:** geen eigen route: het antwoord 403 als `gebruiker` niets geeft (`server.mjs:1499-1510`); `GET /opslot.js` (`server.mjs:1205`, `server.mjs:1326`); `dztOffline.opSlot` (`dzt-schil.js:357-360`).
- **Regels:** De pagina komt alleen bij een `GET` die geen `/api/` is, met `text/html` in `Accept` en niet op `mijn.` (`server.mjs:1504`); al het andere is 403 als JSON (`server.mjs:1509`). `/opslot.js` is op elk adres zonder aanmelding te halen (`server.mjs:1325-1326`). Het script wist uit `localStorage` de sleutels die beginnen met `dzt.off.`, `uren.off.k:`, `dzt-home-` en `dzt-klaargezet-` (`opslot.js:18`), de cache `dzt-kennis` (`opslot.js:20`), de winkels `kopie`, `beeld` en `project` van `dzt-werk-offline` (`opslot.js:30-35`) en de winkels `cache` en `notities` van `dzt-uren-<id>` (`opslot.js:36-41`). In een browser met `indexedDB.databases` gebeurt dat ook voor andere databases `dzt-uren-<getal>` (`opslot.js:43`). Een database wordt alleen geopend als hij al bestaat (`opslot.js:22-29`). Wat wacht blijft staan: `uren.off.r:`, de winkel `uit` van Werk en de winkels `wachtrij` en `mislukt` van Command (`opslot.js:10-12`; het script raakt ze niet aan). Draait de app toch (de schil kwam uit de cache), dan laadt de schil hetzelfde script zodra `GET /api/ik` 403 als JSON geeft (`dzt-schil.js:463`, `app.js:197`, `urenapp/urenapp.js:64`, `werk/scherm.js:102`).
- **Gegevens:** geen tabel; `localStorage`, Cache-opslag en IndexedDB op het toestel.
- **Toets:** `urenapp/toets.mjs:52-70`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het antwoord zonder account | `server.mjs:1499-1510` |
| `opslot.js` | `opslot.js:14-44` |
| `opSlot` | `dzt-schil.js:357` |
