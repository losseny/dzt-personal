# KNS-08 Stand: tegels met bron en de trechter

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** tegels met het kwartaaldoel, de pijplijn, de gewogen waarde, de winkans, de doorlooptijd, het aantal verstuurde offertes, de stille kansen en de stille klanten; een tik toont de bron. Daaronder de trechter van vier weken.
- **Stand in v1:** aan (achter `salesapp`). `[gecontroleerd]`.
- **Wie:** zie KNS-01; de tegel Kwartaal alleen voor de eigenaar (`salesapp/routes.mjs:59`).
- **Schermen:** DZT Sales › Stand (`salesapp/salesapp.js:266-288`).
- **Routes, functie of taak:** `stand` (`salesapp/kern.mjs:36-59`) binnen `GET /api/salesapp` (`salesapp/routes.mjs:72`); `zonderBron` (`salesapp/kern.mjs:143-149`).
- **Regels:** winkans = akkoord / besloten versies van `offerte_versie` in de laatste 12 maanden (`salesapp/kern.mjs:37-38`, `salesapp/kern.mjs:50-51`); doorlooptijd = mediaan van uitgegeven tot akkoord (`salesapp/kern.mjs:52`); verstuurd = alle versies in die periode (`salesapp/kern.mjs:53`). Stille kansen komen uit Opvolgen; stille klanten uit de klantprofielen, of "geen Notion-koppeling" (`salesapp/kern.mjs:54-57`). Elk getal is `N`, `G` of `E` met een bron (`salesapp/kern.mjs:18-22`). Een bron die niet gelezen is, toont "niet gelezen" (`salesapp/salesapp.js:262`).
- **Gegevens:** leest `offerte_versie`; de trechter uit `kantoor_lead` en `offerte_versie` (`salesapp/kern.mjs:49`).
- **Toets:** `salesapp/toets.mjs:31`; `zonderBron` in `salesapp/toets.mjs:8`.
- **Zekerheid:** `[gecontroleerd]`. De berekening van `leesTrechter` en `kwartaalVoorBoard` is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stand`, `mediaan`, `zonderBron`, `WINKANS_MAANDEN` | `salesapp/kern.mjs:36`, `salesapp/kern.mjs:25`, `salesapp/kern.mjs:143`, `salesapp/kern.mjs:14` |
| `standBlok`, `tegel` | `salesapp/salesapp.js:266`, `salesapp/salesapp.js:260` |
