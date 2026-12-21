# CMD-46 Command op het beginscherm van het toestel

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het manifest `manifest.json` waarmee een toestel Command als app op het beginscherm kan zetten: naam, startadres,
  weergave zonder browserbalk, kleuren en iconen. De pagina zelf geeft daarnaast een eigen icoon en naam voor de iPhone mee.
- **Stand in v1:** aan; geen flag. De pagina koppelt het manifest altijd (`index.html:3`) en de server serveert het als vast bestand
  (`server.mjs:1202`).
- **Wie:** iedereen die de pagina van Command opent. Op het portaal komt `/manifest.json` voorbij het eerste slot als vast bestand
  (`server.mjs:1258`, `server.mjs:1404`); het staat niet in `PORTAAL_SCHIL` (`server.mjs:268`), dus het tweede slot laat daar alleen
  de eigenaar of een leesrecht uit `portaalLeesMag` door (`server.mjs:1550`). Het eigenaar-slot laat het door omdat het geen
  `.html` is (`server.mjs:1533`).
- **Schermen:** geen eigen scherm. Het manifest hoort bij de pagina van Command ([CMD-01](cmd-01-de-pagina-van-command.md)) op `/`
  en, op het portaal, op `/command` (`server.mjs:1587`).
- **Routes, functie of taak:** `GET /manifest.json`, in `STATISCH` met het type `application/manifest+json` (`server.mjs:1202`),
  geserveerd via `schil` met ETag en `private, no-cache` (`server.mjs:1603-1604`, `server.mjs:1283-1288`). De iconen:
  `GET /icoon-180.png`, `GET /icoon-192.png`, `GET /icoon-512.png` uit `iconen/` (`server.mjs:1207`).
- **Regels:**
  - Naam en korte naam zijn `DZT Command` (`manifest.json:2-3`).
  - `start_url` en `scope` zijn `/` (`manifest.json:4-5`); `id` is `/` (`manifest.json:30`).
  - `display` is `standalone` (`manifest.json:6`).
  - Achtergrond- en themakleur zijn `#0f2a3d` (`manifest.json:7-8`); de pagina zet dezelfde themakleur in een `meta`-tag
    (`index.html:3`).
  - Taal `nl` (`manifest.json:9`).
  - Drie iconen: `/icoon-192.png` als `any` (`manifest.json:11-16`), `/icoon-512.png` als `any` (`manifest.json:17-22`) en
    `/icoon-512.png` als `maskable` (`manifest.json:23-28`).
  - Het manifest heeft geen `share_target`, `shortcuts` of `description` (`manifest.json:1-31`).
  - De pagina vraagt het manifest op met `crossorigin="use-credentials"` (`index.html:3`).
  - Voor de iPhone geeft de pagina los van het manifest `apple-touch-icon` `/icoon-180.png`, `apple-mobile-web-app-capable`,
    de titel `DZT Command` en de statusbalk `black-translucent` (`index.html:3`). Het icoon van 180 staat niet in het manifest
    (`manifest.json:10-29`).
  - De servicewerker zet `/manifest.json`, `/icoon-180.png` en `/icoon-192.png` bij het installeren in de cache; `/icoon-512.png`
    staat niet in `VOORAF` (`sw.js:12`).
  - De andere schillen hebben elk een eigen manifest met een eigen pad (`server.mjs:1191`, `server.mjs:1195`, `server.mjs:1213`,
    `server.mjs:1218`, `server.mjs:1221`, `server.mjs:1231`, `server.mjs:1245`); alleen voor `/werk.webmanifest` past de server
    `id`, `start_url` en `scope` per adres aan (`server.mjs:1597-1601`). Voor `manifest.json` doet hij dat niet.
- **Gegevens:** geen tabel. Op het toestel staat het manifest in Cache Storage `dzt-schil-18` (`sw.js:11-12`).
- **Toets:** `toets.mjs:2572` (de drie iconen geven een PNG) en `toets.mjs:2573-2574` (de naam `DZT Command` en een `maskable` icoon
  van 512x512).
- **Zekerheid:** `[gecontroleerd]`. Hoe een toestel het manifest gebruikt als Command op `/command` op het portaal draait, waar
  `start_url` `/` de portaalpagina is (`server.mjs:1586`), is niet nagegaan `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het manifest | `manifest.json:1-31` |
| de koppeling in de pagina en de iPhone-tags | `index.html:3` |
| `STATISCH` (manifest en iconen) | `server.mjs:1202`, `server.mjs:1207` |
| serveren via `schil` | `server.mjs:1283-1288`, `server.mjs:1603-1604` |
| de sloten op het portaal | `server.mjs:1258`, `server.mjs:1404`, `server.mjs:1533`, `server.mjs:1550` |
| in de cache van de servicewerker | `sw.js:12` |
| de toets | `toets.mjs:2572-2574` |
