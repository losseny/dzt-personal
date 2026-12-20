# PRF-06 De profielfoto serveren en de avatar in elke schil

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** overal waar een persoon wordt getoond staat zijn foto of, als die er niet is, zijn initialen. De server geeft de foto alleen aan ingelogde collega's.
- **Stand in v1:** aan; geen flag (`profiel/routes.mjs:90-96`, `dzt-schil.js:592-602`). `[gecontroleerd]`.
- **Wie:** de eigen kring: ingelogd, geen agent en een rol die niet in `BUITEN_KRING` staat (`agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`) (`hulp.mjs:13-14`) (`profiel/routes.mjs:91`).
- **Schermen:** geen eigen scherm. De avatar staat in de kop van de schil (`dzt-schil.js:960`), op Home (`portaal/portaal.js:460`, `portaal/portaal.js:471`), op `#team`, `#profiel` en `#wieiswaar` (`portaal/portaal.js:1296`, `portaal/portaal.js:1454`, `portaal/portaal.js:1476`) en in de ranglijst van het seizoen (`werk/scherm.js:4828`).
- **Routes, functie of taak:** `GET /api/profielfoto/:id` (`profiel/routes.mjs:90-96`); `window.dztAvatar` (`dzt-schil.js:592-602`). De schil haalt bij het laden `GET /api/profiel` op voor de eigen avatar (`dzt-schil.js:715`).
- **Regels:** Een id dat geen geldig geheel getal is geeft 404 (`profiel/routes.mjs:92`). Alleen een foto van iemand uit de kring; anders 404 (`profiel/routes.mjs:93-94`). Het antwoord is het bestand met zijn type, de naam `profiel-<id>` en `private, max-age=86400` (`profiel/routes.mjs:95`); de server zet die waarde in `cache-control` (`server.mjs:1642`). Het stempel is `foto_op` in milliseconden (`profiel/routes.mjs:13`); de avatar zet het als `?v=` in het adres (`dzt-schil.js:598`). Zonder `foto` of `id` toont de avatar de beginletters van de eerste twee woorden van de naam (`dzt-schil.js:595-596`, `dzt-schil.js:602`); laadt de afbeelding niet, dan ook (`dzt-schil.js:600`). De paden `profiel`, `profielen` en `profielfoto` staan in `PORTAAL_PAD` (`server.mjs:267`); in de gelezen regel van `WERK_PAD` komen ze niet voor (`server.mjs:250`).
- **Gegevens:** leest `profiel`, `gebruiker`.
- **Toets:** `profiel/toets.mjs:65`, `profiel/toets.mjs:102`.
- **Zekerheid:** `[gecontroleerd]`; op welke hosts de route verder bereikbaar is, is alleen voor het portaal en Werk nagegaan.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/profielfoto/:id'`, `STEMPEL` | `profiel/routes.mjs:90`, `profiel/routes.mjs:13` |
| `window.dztAvatar` | `dzt-schil.js:592` |
| `PORTAAL_PAD` | `server.mjs:267` |
