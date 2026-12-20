# PRF-02 Een profielfoto zetten of weghalen

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega kiest een foto voor zijn profiel of haalt hem weer weg. De browser maakt er een klein vierkant van voordat hij wordt verstuurd.
- **Stand in v1:** aan; geen flag (`profiel/routes.mjs:75-87`). `[gecontroleerd]`.
- **Wie:** de eigen kring: ingelogd, geen agent en een rol die niet in `BUITEN_KRING` staat (`agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`) (`hulp.mjs:13-14`); alleen de eigen foto (`profiel/routes.mjs:82-83`, `profiel/routes.mjs:87`).
- **Schermen:** het portaal, `#profiel`: de knoppen Foto kiezen of Andere foto en Foto weghalen (`portaal/portaal.js:1311-1315`, `portaal/portaal.js:1345-1349`).
- **Routes, functie of taak:** `POST /api/profielfoto` (`profiel/routes.mjs:75-86`); `DELETE /api/profielfoto` (`profiel/routes.mjs:87`, `fotoWeg` `profiel/routes.mjs:43-49`); `verklein` in de browser (`portaal/portaal.js:1283-1293`).
- **Regels:** De browser weigert een ander type dan JPEG, PNG of WebP en een bestand boven 25 MB, snijdt het midden vierkant uit en maakt een JPEG van 256 bij 256 pixels (`portaal/portaal.js:1284-1290`). De server neemt alleen het veld `data` (base64) aan, met een grens op de lengte (`profiel/routes.mjs:77-78`), bepaalt het type op de eerste bytes (JPEG, PNG of WebP) en weigert de rest (`profiel/routes.mjs:16-22`, `profiel/routes.mjs:80`); hooguit 5 MB (`profiel/routes.mjs:11`, `profiel/routes.mjs:81`). De foto staat als `bytea` in `profiel` met `foto_type` en `foto_op` (`profiel/routes.mjs:82-83`); de database eist dat die drie samen gevuld of samen leeg zijn (`migraties/1115-profiel.sql:14`). Audit `profiel.foto` met code `gezet` (`profiel/routes.mjs:84`). Weghalen maakt de drie kolommen leeg en schrijft de audit met code `weg` alleen als er een foto was (`profiel/routes.mjs:46-47`). Het antwoord geeft het stempel van de foto terug (`profiel/routes.mjs:13`, `profiel/routes.mjs:85`); het scherm meldt het nieuwe profiel aan de schil met de gebeurtenis `dzt-profiel` (`portaal/portaal.js:1201`, `dzt-schil.js:716`).
- **Gegevens:** schrijft `profiel`, `audit_event`.
- **Toets:** `profiel/toets.mjs:48`, `profiel/toets.mjs:73`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/profielfoto'`, `fotoSoort`, `fotoWeg` | `profiel/routes.mjs:75`, `profiel/routes.mjs:16`, `profiel/routes.mjs:43` |
| `verklein` | `portaal/portaal.js:1283` |
