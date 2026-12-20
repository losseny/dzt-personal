# RIT-09 Ritten offline in de wachtrij van Command

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder verbinding komen nieuwe, gewijzigde en weggehaalde eigen ritten in de wachtrij van Command; het scherm toont ze meteen als wachtend. De kopie op het toestel bevat de ritten van de laatste weken en, met `rit.overzicht`, het maandoverzicht en de tarieven.
- **Stand in v1:** aan in de code van Command; de schermen die ritten schrijven staan onder `#uren`, dat is doorgestuurd (`app.js:121`). De wachtrij is het mechanisme van Command (module Uren, URN-42). `[gecontroleerd]`.
- **Wie:** wie in Command een rit schrijft.
- **Schermen:** Command (de wachtrij, `app.js:6436`).
- **Routes, functie of taak:** `WACHTBAAR` met `POST /api/ritten` en `PUT`/`DELETE /api/ritten/:id` (`app.js:5096`); de overlay op `GET /api/ritten` (`app.js:5222`, `app.js:5230`); de lijst om vooraf te laden (`app.js:5282`, `app.js:5286`).
- **Regels:**
  - Een wachtende rit krijgt een negatief id, `row_version` 0 en `wachtend` (`app.js:5230`); een gewijzigde rit legt de wijziging over de serverkopie (`app.js:5222`).
  - Een wachtende rit is in het blok Reizen niet aan te klikken en toont geen bedrag (`app.js:1693`, `app.js:1709`).
  - Parkeerbonnen koppelen gebeurt niet offline (`app.js:1863`, `app.js:1866`).
  - Vanaf Open opent het ritvenster offline zonder vorige ritten als hulp (`app.js:7748-7751`).
  - Het km-voorbeeld (`/api/ritvergoeding`) staat niet op het toestel (`app.js:5332`).
- **Gegevens:** IndexedDB op het toestel (zie [offline en toestellen](../../offline-en-toestellen.md)); op de server `rit` via de routes.
- **Toets:** geen toets gevonden voor de wachtrij van ritten.
- **Zekerheid:** `[gecontroleerd]`; hoe vaak dit in productie nog gebruikt wordt `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `WACHTBAAR`, overlay op `/api/ritten`, vooraf laden, `NIET_LOKAAL` | `app.js:5096`, `app.js:5222`, `app.js:5282`, `app.js:5332` |
