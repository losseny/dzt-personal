# Werk-scherm: gegevens

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Werk-scherm heeft geen eigen tabellen op de server. Het leest en schrijft alleen via de routes van andere modules. Wat het zelf bewaart, staat
op het toestel.

## Op de server

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `feature_flag` | De schakelaars `portaal.offline` en `portaal.offline.team`; per persoon `portaal.offline.account:<id>` | `migraties/1194-portaal-offline.sql:5-8` (de rij per persoon zet `scripts/uren.mjs`) | Gelezen door `/api/ik` (`server.mjs:664`), dat `portaal_offline` teruggeeft aan de schil |
| `command_receipt` | De bon per `idempotency-key`, zodat dezelfde sleutel het eerste antwoord geeft | buiten deze module (zie de module server) | Geschreven door `muteer` bij elke wijziging uit de schil en uit de wachtrij (`server.mjs:1133-1139`) |

## Op het toestel

| Plek | Wat erin staat | Vindplaats |
|---|---|---|
| IndexedDB `dzt-werk-offline`, versie 1, winkel `kopie` | Per pad (`pad`) het ontdane antwoord (`data`) en de tijd (`op`), soms `project` | `werk/offline.js:147-149`, `werk/offline.js:277`, `werk/offline.js:385` |
| winkel `beeld` | Per model (`model:<naam>`) een foto als `data:`-adres, met `project` | `werk/offline.js:148`, `werk/offline.js:395` |
| winkel `project` | Per project op het toestel `id`, `naam`, `klant`, `op`; daarnaast de rijen `#wie` (het account) en `#ontdaan` (opnieuw ontdaan na 20 november 2026) | `werk/offline.js:149`, `werk/offline.js:180-186`, `werk/offline.js:404` |
| winkel `uit` | De wachtrij: `nr` (oplopend), `methode`, `pad`, `sleutel`, `soort`, `wie`, `stand` (`wacht`, `fout`, `conflict`), `gemaakt`, `fout`, `project`, `body` of `wijzig` en `basis` met `row_version`, `wat`, `pogingen`, `laatst`, `conflicten` | `werk/offline.js:149`, `werk/offline.js:284`, `werk/offline.js:293`, `werk/offline.js:129`, `werk/offline.js:112` |
| Cache `dzt-werk-3` | De schil en haar bestanden | `werk/sw.js:10-14` |
| `localStorage` `werk.bordKlein` | Of het bord uitgezoomd is (gebruikt door Projecten) | `werk/scherm.js:1718` |
| Geheugen van het tabblad | `onzeker` (sleutels na een time-out), `uitCache` in de werker | `werk/scherm.js:69`, `werk/sw.js:26` |

## Eenheden en vaste afspraken

- Tijden op het toestel zijn milliseconden sinds 1970 (`Date.now()`); de houdbaarheid is `14 * 864e5` ms (`werk/offline.js:136`).
- Datums op het scherm zijn in `Europe/Amsterdam` (`werk/scherm.js:217-219`).
- Minuten worden als `u:mm` getoond (`werk/scherm.js:220`); een bedrag in centen als euro (`werk/scherm.js:4453`).
- De tijd van schrijven gaat als ISO-tekst in de kop `x-dzt-geschreven` (`werk/offline.js:315`).
