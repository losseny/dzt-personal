# MKT-17 Video's uit Google Drive

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet de marketingvideo's (mp4) uit een vaste map in Google Drive, per reeks, met een link om ze in Drive te openen.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01); werkt alleen als Drive gekoppeld is, anders 503 (`marketing/routes.mjs:59-60`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`marketing/routes.mjs:68`; op het portaal in `PORTAAL_EIGENAAR_ROUTES`, `server.mjs:285`).
- **Schermen:** `/marketing#video` (`video`, `marketing/scherm.js:93-106`); het tabblad staat er alleen voor de eigenaar (`marketing/scherm.js:270`, `marketing/scherm.js:297`).
- **Routes, functie of taak:** `GET /api/marketingvideo` (`marketing/routes.mjs:68`), met `videos` (`marketing/routes.mjs:56-65`) en `lijstMetPad` en `toegang` uit `drive.mjs` (`drive.mjs:134-146`, `drive.mjs:63-75`).
- **Regels:** alleen bestanden met type `video/mp4` waarvan de eerste map in het pad de vaste mapnaam is (`marketing/routes.mjs:61`); gesorteerd op submap en naam (`marketing/routes.mjs:62`). De lijst blijft 300.000 ms in het geheugen van het proces (`marketing/routes.mjs:56-58`, `marketing/routes.mjs:63`). Alleen lezen; de bestanden blijven in Drive (commentaar `marketing/routes.mjs:53-55`). Het scherm groepeert per submap en klapt mappen die op werkbestanden lijken in (patroon `WERK`, `marketing/scherm.js:92`, `marketing/scherm.js:101-105`); grootte in MB (`marketing/scherm.js:97`).
- **Gegevens:** geen tabel; leest Google Drive.
- **Toets:** geen toets gevonden voor deze route.
- **Zekerheid:** `[gecontroleerd]`; de scope van de Drive-koppeling staat alleen in het commentaar (`marketing/routes.mjs:54`) `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/marketingvideo'`, `videos`, `videoCache` | `marketing/routes.mjs:68`, `marketing/routes.mjs:57`, `marketing/routes.mjs:56` |
| `lijstMetPad`, `toegang` | `drive.mjs:134`, `drive.mjs:63` |
| `video`, `WERK` | `marketing/scherm.js:93`, `marketing/scherm.js:92` |
