# SRV-17 Statische bestanden serveren

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server levert de pagina's, scripts, stijlbestanden, manifesten, iconen en plaatjes van alle schillen uit één vaste tabel. Er is geen map die als geheel wordt geserveerd.
- **Stand in v1:** aan.
- **Wie:** wie het pad mag openen volgens host en rol (SRV-07, SRV-12). Lettertypen, `/logo-icon.png`, `/dzt-app.css`, `/dzt-schil.js`, `/logo-wit.png` en `/opslot.js` zijn openbaar (`server.mjs:1320-1326`).
- **Schermen:** alle pagina's van het portaal lopen hierlangs; zie `inventaris/schermen.md` voor de lijst per pagina.
- **Routes, functie of taak:** de tabel `STATISCH` (`server.mjs:1187-1246`), `bestand` (`server.mjs:470-477`), `schil` (`server.mjs:1283-1289`), `zelfdeTag` (`server.mjs:1248`), `FONTS` (`server.mjs:1249`), de algemene regel `GET` op een pad uit `STATISCH` (`server.mjs:1603-1605`).
- **Regels:**
  - `STATISCH` koppelt een pad aan een bestand en een type. In de letterlijke tabel staan 79 paden (telling in `inventaris/schermen.md`); daarbij komen de plaatjes van Groei en Learning uit de lijsten `GROEI_BEELDEN`, `LEARNING_BEELDEN` en `SESSIE_BEELDEN` (`server.mjs:1209`, `server.mjs:1246`).
  - Een bestand wordt van schijf gelezen en in het geheugen gehouden zolang wijzigingstijd en grootte gelijk blijven; die controle gebeurt bij elk verzoek (`server.mjs:467-477`).
  - Elk statisch antwoord krijgt een ETag (sha1 van de inhoud, één keer berekend per inhoud) en `cache-control: private, no-cache`; komt de tag overeen dan volgt 304 (`server.mjs:1275`, `server.mjs:1283-1289`). Een zwakke tag (`W/`) en een lijst van tags tellen mee (`server.mjs:1247-1248`).
  - Lettertypen: alleen vier bestandsnamen onder `/fonts/`, uit `offertekit/assets/fonts/`, met `cache-control: public, max-age=31536000, immutable` (`server.mjs:1249`, `server.mjs:1321-1322`).
  - `/werk.webmanifest` wordt op de Werk-hosts herschreven: `id`, `start_url`, `scope` en de actie van `share_target` worden `/` (`server.mjs:1597-1602`).
  - De startpagina hangt af van host en rol (SRV-07, SRV-12).
  - Pagina's buiten `STATISCH` die de server rechtstreeks met `bestand(...)` leest: `login.html`, `klantportaal/login.html`, `oplevering/akkoord.html`, `oplevering/akkoord.js`, `webofferte/link.html`, `webofferte/link.js`, `eigenaarslot/slot.html`, `eigenaarslot/slot.js` (`server.mjs:1352-1381`, `server.mjs:1495`, `server.mjs:1518-1519`).
- **Gegevens:** geen tabellen; bestanden van schijf.
- **Toets:** `toets.mjs:259-261` (`/`, een lettertype en een pad buiten de lijst van lettertypen).
- **Zekerheid:** `[gecontroleerd]`. Niet nagegaan of elk bestand uit `STATISCH` op het meetpunt bestaat `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `STATISCH` | `server.mjs:1187` |
| `bestand` | `server.mjs:471` |
| `schil` | `server.mjs:1283` |
| `FONTS`, `zelfdeTag` | `server.mjs:1249`, `server.mjs:1248` |
| Manifest van Werk per adres | `server.mjs:1599` |
