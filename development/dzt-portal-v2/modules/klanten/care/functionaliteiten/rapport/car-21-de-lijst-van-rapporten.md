# CAR-21 De lijst van rapporten

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de rapporten die iemand mag zien, nieuwste eerst, met klant, periode, stand en of de tekst nog geschreven wordt; op de klantkaart alleen die van de klant. De eigenaar krijgt er de contracten (om zelf een rapport te maken, met de stand van de welkomstmail) en het team (om een techneut te kiezen) bij.
- **Stand in v1:** aan (`care/rapport.mjs:503-516`). `[gecontroleerd]`.
- **Wie:** iedereen behalve het agent-account krijgt antwoord, maar alleen de rapporten waar `magBij` geldt: de eigenaar, de vaste techneut van het contract of wie het ticket van dat rapport op zijn naam heeft (`care/rapport.mjs:461`, `care/rapport.mjs:505`, `care/rapport.mjs:508`). De eigenaar: niet het agent-account, `cc.eigenaar` en het e-mailadres van `EIGENAAR` (`care/rapport.mjs:453`, `server.mjs:316`).
- **Schermen:** `/carerapport` zonder hash (CAR-30); klantkaart, blok Care-reis, kop Care-rapporten met een link naar `/carerapport#<id>` (`app.js:9026-9033`); het akkoordvenster leest er het team uit (`sales/schermen.js:215`); het scherm per rapport leest het team voor de contractkaart (`care/rapport-scherm.js:167`).
- **Routes, functie of taak:** `GET /api/carerapporten` met optioneel `?klant=` (`care/rapport.mjs:504`).
- **Regels:** hooguit 100 rijen voordat er op recht wordt gefilterd (`care/rapport.mjs:508`). De contracten van de eigenaar slaan democlanten over (`care/rapport.mjs:513`). Het team: actieve gebruikers met de rol admin, manager, medewerker, techlead of stagiair (`care/rapport.mjs:515`). De stand van de welkomstmail is die van de laatste rij in `care_mail` per contract (`care/rapport.mjs:511`).
- **Gegevens:** leest `care_rapport`, `care_contract`, `klant`, `gebruiker`, `werkitem`, `care_mail`.
- **Toets:** `care/toets-rapport.mjs:158`, `care/toets-rapport.mjs:166`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/carerapporten'`, `RIJ`, `magBij`, `isEigenaar` | `care/rapport.mjs:504`, `care/rapport.mjs:455`, `care/rapport.mjs:461`, `care/rapport.mjs:453` |
