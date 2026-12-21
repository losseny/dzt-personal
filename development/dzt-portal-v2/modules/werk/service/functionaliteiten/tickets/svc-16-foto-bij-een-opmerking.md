# SVC-16 Foto bij een opmerking

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** hooguit vier foto's bij een interne opmerking, verkleind in de browser; ze bekijken in het werklog.
- **Stand in v1:** achter `werk` en `werk.schrijver` (schrijven); lezen achter `werk`. `[gecontroleerd]`.
- **Wie:** wie het item mag zien of wijzigen.
- **Schermen:** Foto toevoegen bij de opmerking en de foto's in het werklog (`werk/scherm.js:1578-1597`, `werk/scherm.js:1058`).
- **Routes, functie of taak:** `POST /api/werk/:id/opmerking` met `fotos` (`werk/routes.mjs:597-598`, `werk/routes.mjs:610`); `GET /api/werk/:id/foto?f=` (`werk/routes.mjs:407-414`); `werk/foto.mjs`.
- **Regels:** hooguit 4 per opmerking, JPEG, PNG of WebP waarvan de eerste bytes kloppen, hooguit 3 MB (`werk/foto.mjs:5-19`). Alleen een foto zonder tekst krijgt de tekst "Foto" of "n foto's" (`werk/foto.mjs:36`). Een foto bij een bericht voor de klant geeft 400 (`werk/routes.mjs:601`). De browser verkleint tot een lange zijde van 1800 px als JPEG (`werk/scherm.js:1582-1586`). Lezen alleen via het item; een foto van een ander item geeft 404 (`werk/routes.mjs:408-412`); cache privé een dag (`werk/routes.mjs:413`). In de database alleen INSERT en SELECT (`migraties/1298-opmerking-foto.sql:20-21`).
- **Gegevens:** schrijft en leest `opmerking_foto`.
- **Toets:** geen toets gevonden in de gelezen kopregels `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesFotos`, `bewaarFotos`, `fotosPer` | `werk/foto.mjs:11`, `werk/foto.mjs:22`, `werk/foto.mjs:27` |
| `'GET /api/werk/:id/foto'` | `werk/routes.mjs:407` |
| `fotoLezen`, `fotoKiezer` | `werk/scherm.js:1578`, `werk/scherm.js:1588` |
