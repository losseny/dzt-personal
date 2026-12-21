# CAR-03 Care-contract bij akkoord op een Care-offerte

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het akkoord op een Care-offerte vraagt het akkoordvenster de contractgegevens; het contract wordt in dezelfde transactie als het akkoord gemaakt, met techneut en aanspreekvorm. Zonder die gegevens komt er een rij op Open om het contract af te maken.
- **Stand in v1:** aan (`server.mjs:924`, `sales.mjs:320-330`). `[gecontroleerd]`.
- **Wie:** wie het akkoord zet; het contract gaat door dezelfde keuring als `POST /api/care`, dus `factuur.schrijven` (`server.mjs:924`, `care.mjs:150`).
- **Schermen:** het akkoordvenster in Sales, blok Care-contract (`sales/schermen.js:196-229`): start, einde, bedrag, periode, inbegrepen uren, vaste techneut, contactpersoon, e-mail, aanspreekvorm en een vinkje voor de termijnfacturen uit de offerte. De keuzelijst van de techneut komt uit `GET /api/carerapporten` (`sales/schermen.js:215`).
- **Routes, functie of taak:** geen eigen route; `careContract` geeft `POST /api/care` door (`server.mjs:924`); `statusWissel` in `sales.mjs` roept het aan (`sales.mjs:323-328`).
- **Regels:** het contract krijgt omschrijving, periode, bedrag, uren, start, einde, contactnaam en contactadres; de omschrijving valt terug op de titel van de offerte (`sales.mjs:324-325`). Daarna worden `techneut_id` en `rapport_vorm` apart gezet; de techneut moet een actieve gebruiker zijn die geen agent, partner, marketing of kantoorscherm is (`sales.mjs:326-327`). Zonder `care` in het verzoek wordt het antwoord `afmaken` (`sales.mjs:329`). Weigert de keuring, dan gaat het hele akkoord terug: dat volgt uit de gedeelde transactie `c` `[gecontroleerd]` voor de aanroep, de rest van `statusWissel` is niet gelezen.
- **Gegevens:** schrijft `care_contract`, `project`.
- **Toets:** geen toets gevonden in de gelezen kopregels van `care/`; `toets.mjs` niet op dit punt doorzocht `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de regels `sales.mjs:318-330`; de rest van het akkoord hoort bij de module offertes.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `careContract`, `statusWissel`, `akkoordVenster` | `server.mjs:924`, `sales.mjs:240`, `sales/schermen.js:196` |
| De rij `contract` op Open | `regels/routes.mjs:36-38` |
