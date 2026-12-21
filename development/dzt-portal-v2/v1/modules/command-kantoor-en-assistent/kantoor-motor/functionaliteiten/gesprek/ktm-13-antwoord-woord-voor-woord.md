# KTM-13 Antwoord woord voor woord

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** terwijl een medewerker antwoordt, verschijnt de tekst zin voor zin in het gesprek; zolang iemand nadenkt staan er puntjes.
- **Stand in v1:** aan; alleen bij een gewone chat, niet bij de Board en niet bij Zoek uit (`kantoor/motor.mjs:917`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** het scherm Kantoor (`regelSnel`, `app.js:10370-10388`); het Chief-gesprek op Vandaag (`app.js:6745`).
- **Routes, functie of taak:** `GET /api/kantoor?alleen=schrijft` (`kantoor/routes.mjs:418-421`): per medewerker de tussenstand, wie bezig is en welke vragen nog in de wachtrij staan; `tussenstand` (`kantoor/motor.mjs:387-401`); `deelAntwoord` (`kantoor/kern.mjs:835-853`).
- **Regels:** de tussenstand wordt hooguit elke 400 ms weggeschreven (`DEEL_MS`, `kantoor/motor.mjs:47`, `kantoor/motor.mjs:394`), alleen hele zinnen die de eindkeuring ook doorlaat (`kantoor/motor.mjs:391`), hooguit 6000 tekens (`kantoor/motor.mjs:397`) en weg zodra het antwoord er staat (`kantoor/motor.mjs:399`). De app vraagt het elke halve seconde zolang iemand bezig is (`app.js:10372-10386`). Dit antwoord wordt nooit op het toestel bewaard (`app.js:6519`).
- **Gegevens:** schrijft en leest `kantoor_schrijft`; leest `kantoor_open`.
- **Toets:** `kantoor/toets.mjs:414`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `alleen=schrijft`, `tussenstand`, `deelAntwoord`, `regelSnel` | `kantoor/routes.mjs:418`, `kantoor/motor.mjs:387`, `kantoor/kern.mjs:835`, `app.js:10370` |
