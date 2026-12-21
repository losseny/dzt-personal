# MKT-33 De ronde content

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de achtergrondtaak die elke minuut één ding doet voor de Content Hub: een gevraagde vertaling, het uitschrijven van een video of één render.
- **Stand in v1:** aan zodra de server draait zonder `UREN_PG` (`server.mjs:2262`, `server.mjs:2312-2313`); de ronde kijkt niet naar de flag `content` (`content/routes.mjs:196-243`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de stand is te zien in de lijst en de editor (MKT-21, MKT-26).
- **Routes, functie of taak:** `elke('content', 60e3, ...)` (`server.mjs:2312-2313`), soort `ai` in `SOORT` (`achtergrond.mjs:40`); `contentRonde` (`content/routes.mjs:196-243`).
- **Regels:** de volgorde per ronde (`content/routes.mjs:196-243`):
  1. Eerst de oudste gevraagde vertaling, ook zonder ffmpeg (`content/routes.mjs:197-204`; MKT-27).
  2. Zonder ffmpeg stopt de ronde met `geen_ffmpeg` (`content/routes.mjs:205`); ffmpeg zoekt hij in `DZT_FFMPEG`, standaard `C:/dzt-tools/ffmpeg/bin` (`content/media.mjs:14`, `content/media.mjs:18`).
  3. Daarna de oudste video in `wacht` of `uitschrijven` vóór een video in `renderen` (`content/routes.mjs:206-207`); niets te doen geeft `niets` (`content/routes.mjs:208`).
  4. Uitschrijven (MKT-24) of één render (MKT-28).
  Een rij die bij een herstart halverwege bleef, pakt de volgende ronde weer op, omdat `uitschrijven` en `renderen` in de zoekvraag staan (`content/routes.mjs:7-8`, `content/routes.mjs:206`). Een fout zet de video op `fout` met een code van hooguit 80 tekens (`content/routes.mjs:210-214`). In log en audit alleen ids en codes volgens het commentaar (`content/routes.mjs:10`). Een gedeeltelijke index op de drie actieve statussen (`migraties/1141-content.sql:24`).
- **Gegevens:** leest en schrijft `content_item`; bestanden in de map van elke video.
- **Toets:** `content/toets.mjs:115`, `content/toets.mjs:140`, `content/toets.mjs:161`, `content/toets.mjs:190`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `contentRonde` | `content/routes.mjs:196` |
| `elke('content', ...)` | `server.mjs:2312` |
| `ffmpegAanwezig` | `content/media.mjs:18` |
