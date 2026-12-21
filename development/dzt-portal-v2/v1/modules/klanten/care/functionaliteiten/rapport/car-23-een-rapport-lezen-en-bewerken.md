# CAR-23 Een rapport lezen en bewerken

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar of de techneut opent een rapport, ziet wat de poort nog tegenhoudt en bewerkt de inhoud: aanspreekvorm, omgeving, opening, de vier cijfers, wat we deden, het incident, uren en team, opgeloste meldingen, de stand van het systeem, de zin over Neryx, de werkpunten, wat we van de klant nodig hebben en de slotvraag.
- **Stand in v1:** aan (`care/rapport.mjs:517-520`, `care/rapport.mjs:570-583`). `[gecontroleerd]`.
- **Wie:** `magBij`: de eigenaar, de vaste techneut of wie het ticket op zijn naam heeft; voor ieder ander en voor het agent-account 404 (`care/rapport.mjs:461-467`).
- **Schermen:** `/carerapport#<id>` (`care/rapport-scherm.js:89-161`): een formulier met kaarten per onderdeel, rijen met plus en kruisje, een lijst van fouten van de poort bovenaan; bij `goedgekeurd` alles alleen lezen (`care/rapport-scherm.js:115`, `care/rapport-scherm.js:119`). Knop Bewaar (`care/rapport-scherm.js:152`).
- **Routes, functie of taak:** `GET /api/carerapporten/:id` (`care/rapport.mjs:517`), `PUT /api/carerapporten/:id` (`care/rapport.mjs:571`).
- **Regels:** lezen geeft de inhoud door `schoon`, de bron, de stand, het ticket, wie controleerde en de fouten van de poort; bij `goedgekeurd` geen fouten (`care/rapport.mjs:499-501`, `care/rapport.mjs:519`). De eigenaar krijgt de laatste klaar-mail en de stand van `care.mail` (`care/rapport.mjs:519`). Bewaren: niet bij `goedgekeurd` (409), `row_version` moet gelijk zijn (409), `inhoud` moet een object zijn (`care/rapport.mjs:573-575`). Nummer, periode, kop, maanden en klantnaam blijven die van het oude rapport (`care/rapport.mjs:576-578`). Bewaren zet de stand terug op `concept`, wist wie controleerde en zet een wachtende tekst op `geen` (`care/rapport.mjs:579-580`). Audit `care.rapport_bewaard` (`care/rapport.mjs:581`). Het scherm bewaart vóór elke knop als er iets veranderd is en waarschuwt bij weggaan (`care/rapport-scherm.js:93-108`, `care/rapport-scherm.js:40`, `care/rapport-scherm.js:186-190`).
- **Gegevens:** leest en schrijft `care_rapport`; leest `care_contract`, `klant`, `gebruiker`, `werkitem`, `care_mail`, `feature_flag`.
- **Toets:** `care/toets-rapport.mjs:166`, `care/toets-rapport.mjs:178`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/carerapporten/:id'`, `'PUT /api/carerapporten/:id'`, `lees`, `uit` | `care/rapport.mjs:517`, `care/rapport.mjs:571`, `care/rapport.mjs:462`, `care/rapport.mjs:499` |
| `rapport` (scherm), `rijen`, `veld` | `care/rapport-scherm.js:89`, `care/rapport-scherm.js:77`, `care/rapport-scherm.js:72` |
