# CMD-23 Wachtrij voor wijzigingen

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder verbinding gaat een toegestane wijziging in een wachtrij op het toestel en staat ze meteen als wachtend in de lijsten.
  Al het andere geeft "dit kan alleen met verbinding".
- **Stand in v1:** aan op app.
- **Wie:** de ingelogde gebruiker.
- **Schermen:** de schermen van uren, ritten, bonnen, notities, de klantdossiers, DZT Mail en de werklijst.
- **Routes, functie of taak:** `WACHTBAAR` (`app.js:5096-5098`), `inWachtrij` (`app.js:5173-5188`), `wachtrijItem` (`app.js:5190-5205`),
  `metWachtrij` en `OVERLAY` (`app.js:5099`, `app.js:5207-5240`).
- **Regels:**
  - Wachtbaar: `POST`, `PUT` en `DELETE` op `/api/uren`, `/api/ritten`, `/api/declaraties`, `/api/notities`; `POST
    /api/notities/:id/vragen`, `POST /api/notities/:id/dossier`, `POST /api/dossier/:id` (`app.js:5096-5098`); `POST
    /api/v1/threads/:id/done|folder` (`app.js:5340`); `POST /api/v1/werkitems/:id` met de acties `akkoord`, `niet_nodig` en `bewaar`
    (`app.js:6344`, `app.js:5403`).
  - Een nieuw item krijgt een negatief id en `wachtend: true` (`app.js:5186`).
  - Meer wijzigingen op één item worden samengevoegd op de versie waarop je begon; wijzigen en daarna weghalen wordt alleen weghalen
    (`app.js:5175-5183`).
  - Een wachtend item kun je lezen, een wachtende notitie wijzigen (samenvoegen) en weghalen (niet versturen); al het andere geeft 409
    (`app.js:5190-5205`).
  - Is het al verstuurd, dan gaat een verzoek op het negatieve id door naar het echte id (`app.js:5193-5194`).
  - `metWachtrij` voegt wachtende items toe aan uren, ritten, bonnen en notities en past wijzigingen en verwijderingen toe
    (`app.js:5214-5239`); andere modules voegen een eigen functie toe aan `OVERLAY` (`app.js:5249`, `app.js:5361`, `app.js:6346`,
    `app.js:7655`).
- **Gegevens:** IndexedDB `dzt-uren-<id>`: `wachtrij`.
- **Toets:** geen toets van de wachtrij van Command gevonden in de gelezen delen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `WACHTBAAR`, `OVERLAY` | `app.js:5096-5099`, `app.js:5340`, `app.js:6344` |
| `inWachtrij`, `wachtrijItem`, `metWachtrij` | `app.js:5173-5240` |
| Notitievragen over de kopie | `app.js:5242-5254` |
