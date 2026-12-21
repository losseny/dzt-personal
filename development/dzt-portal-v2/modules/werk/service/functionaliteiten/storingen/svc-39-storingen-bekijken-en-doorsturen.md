# SVC-39 Storingen bekijken en doorsturen

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** apparaten met een melding in de laatste 7 dagen, per klant en project, met per apparaat de reeks van nu; openklappen toont wanneer het uit ging. Per kaart Maak ticket (SVC-40), Doorsturen (op naam zetten met een bericht) en Opmerking.
- **Stand in v1:** achter `werk` en `werk.storing`; met `werk.storing` uit een lege lijst met `aan: false` (`werk/storing.mjs:286`). `[gecontroleerd]`.
- **Wie:** lezen: iedereen met toegang (`werk/storing.mjs:285`); het scherm alleen voor `werk.gebruiken` (`werk/scherm.js:460`). Doorsturen en Opmerking alleen als het portaal schrijft (`werk/scherm.js:514-522`).
- **Schermen:** het vak Storingen onder Tickets (`werk/scherm.js:490`, `werk/scherm.js:494-563`).
- **Routes, functie of taak:** `GET /api/werkstoringen` (`werk/storing.mjs:284-301`); Doorsturen en Opmerking gebruiken `PUT /api/werk/:id` en `POST /api/werk/:id/opmerking`, na zo nodig eerst Maak ticket (`werk/scherm.js:526-551`).
- **Regels:** hooguit 200 apparaten; eerst wat in de laatste 24 uur gemeld is (`werk/storing.mjs:299`). Per apparaat hooguit 100 meldingen van de reeks, het aantal en het aantal in het laatste uur (`werk/storing.mjs:293-296`). Knippert bij 3 of meer meldingen in het laatste uur (`werk/scherm.js:495`, `werk/scherm.js:502`). De kop linkt naar de klantkaart en het project (`werk/scherm.js:556`). Wat langer dan 24 uur stil is, staat onder Eerder deze week (`werk/scherm.js:554`, `werk/scherm.js:562`).
- **Gegevens:** leest `apparaat`, `apparaat_melding`, `klant`, `project`, `projectdoc`, `werkitem`, `gebruiker`.
- **Toets:** `werk/toets-storing.mjs` (wie het mag zien).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkstoringen'` | `werk/storing.mjs:284` |
| `storingKaart`, `storingDoorsturen`, `storingOpmerking`, `storingDeel` | `werk/scherm.js:501`, `werk/scherm.js:530`, `werk/scherm.js:544`, `werk/scherm.js:552` |
