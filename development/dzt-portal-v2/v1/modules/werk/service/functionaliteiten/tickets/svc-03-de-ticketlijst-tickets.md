# SVC-03 De ticketlijst Tickets

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alle open tickets van het team, in groepen Triage (per klant en project), Bezig en wacht, Te doen en Backlog, met de filters Alles open, Zonder eigenaar en Stagepool, een zoekveld ter plekke en daaronder de vakken Storingen, Overig op support en Intake supportmailbox.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** het scherm alleen bij `werk.gebruiken` (`werk/scherm.js:4995`); de route geeft een stagiair altijd alleen zijn eigen items (`werk/routes.mjs:258`).
- **Schermen:** `#open`, in het menu Tickets (`werk/scherm.js:458-492`, `werk/scherm.js:318-340`).
- **Routes, functie of taak:** `GET /api/werk` met `filter` (`werk/routes.mjs:256-286`); het scherm haalt ook `GET /api/werkruis` (SVC-32), `GET /api/werkstoringen` (SVC-39), `GET /api/werk?filter=pool` (SVC-49) en `GET /api/werkintake` (SVC-33) (`werk/scherm.js:459-462`).
- **Regels:** `filter` is `mijn`, `open`, `alle` of `pool` (`werk/routes.mjs:259`). `soort` is standaard `ticket` (`werk/routes.mjs:264`). Hooguit 200 rijen, nieuwste wijziging eerst; met een rij extra weet de route of er meer is (`werk/routes.mjs:280-284`). Het antwoord zegt wie schrijft (`portaal` of `linear`) en geeft het team mee als het portaal schrijft (`werk/routes.mjs:285`). Elk item krijgt een categorie en groep (`werk/routes.mjs:147`). Een Care-klant krijgt een gouden rand (`werk/scherm.js:322`, `werk/kern.mjs:17-19`). Op een rij staat Sluiten als het portaal schrijft (`werk/scherm.js:327`). Voor Linear schrijft, staat onder de lijst tot wanneer uit Linear gelezen is (`werk/scherm.js:343`).
- **Gegevens:** leest `werkitem`, `gebruiker`, `klant`, `project`, `care_contract`, `werk_spiegel`.
- **Toets:** `werk/toets.mjs`; `werk/toets-service.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `LIJST`, `'GET /api/werk'` | `werk/routes.mjs:29`, `werk/routes.mjs:256` |
| `open`, `rij`, `perKlant` | `werk/scherm.js:458`, `werk/scherm.js:318`, `werk/scherm.js:334` |
