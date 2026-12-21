# SVC-18 Uren en timer op een ticket

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een uur boeken of de timer starten op een ticket: het uur komt in de eigen week van Uren, op een gekozen project en taak; het hangt aan het ticket.
- **Stand in v1:** achter `werk`; geen `werk.schrijver` nodig (`werk/routes.mjs:770-791`). `[gecontroleerd]`.
- **Wie:** wie het item mag zien; altijd het eigen uur (`werk/routes.mjs:775`).
- **Schermen:** Uren boeken, Start timer, Timer in het detail, de kaart en de onderbalk (`werk/scherm.js:1659-1698`, `werk/scherm.js:1067`, `werk/scherm.js:313`); de timerkaart met Stop en Weggooien (`werk/scherm.js:281-301`).
- **Routes, functie of taak:** `POST /api/werk/:id/uren` (`werk/routes.mjs:770-781`); `POST /api/werk/:id/timer` (`werk/routes.mjs:784-791`), die `POST /api/timer` van Uren aanroept.
- **Regels:** niet op een taak uit Linear (409, `werk/routes.mjs:772`, `werk/routes.mjs:786`). De keuring is die van Uren (`uurInvoer`, `werk/routes.mjs:774`). Zonder notitie wordt het "sleutel · titel" (`werk/routes.mjs:775`). Een rij in `werk_uur` koppelt uur en ticket (`werk/routes.mjs:778`). Audit `uur.aangemaakt` met bron `werk` (`werk/routes.mjs:779`). De timer krijgt `werkitem_id`; bij stoppen legt Uren de koppeling (`werk/routes.mjs:783`, `werk/routes.mjs:789`). Het scherm zet het project van het ticket en van de klant bovenaan (`werk/scherm.js:1662`).
- **Gegevens:** schrijft `uur`, `werk_uur`, `timer`.
- **Toets:** `werk/toets.mjs` (uren en timer, werk_uur); `werk/toets-service.mjs` (timer, uren, herhaald verzoek).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/uren'`, `'POST /api/werk/:id/timer'` | `werk/routes.mjs:770`, `werk/routes.mjs:784` |
| `urenBlad`, `timerKaart` | `werk/scherm.js:1659`, `werk/scherm.js:281` |
