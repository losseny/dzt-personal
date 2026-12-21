# OFF-19 Akkoord: project, Care-contract en inkooptaken

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een verstuurde offerte op akkoord zetten met een bewijs. In dezelfde transactie: een project (een bestaand van de klant of een
  nieuw), de fases en standaardstappen van de projectsoort, bij een Care-offerte het Care-contract, de termijnfacturen als concept (OFF-23)
  en per leverancier een inkooptaak.
- **Stand in v1:** aan (`sales.mjs:243`, `sales.mjs:287-343`). `[gecontroleerd]`.
- **Wie:** alleen het account van de eigenaar: anders 403 met de melding dat de eigenaar akkoord zelf zet (`sales.mjs:241-243`). De koppeling `offerte_akkoord`
  (agent) mag alleen verstuurd naar akkoord, met bewijs tot 200 tekens en de `row_version` die hij las; voor die aanroep gelden de
  offerte- en factuurrechten van de eigenaar (`sales.mjs:1162-1176`). Op afstand staat de route niet meer in `AGENT_ROUTES`
  (`server.mjs:386-388`).
- **Schermen:** knop Akkoord (`sales/schermen.js:912`) opent `akkoordVenster` (`sales/schermen.js:196-240`): bewijs, bij een nieuw project de
  keuze uit lopende projecten van de klant, de projectsoort (voorgevuld) en de afgesproken oplevering; bij Care het blok Care-contract. Knop
  Akkoord bevestigen vanuit de webpagina-kaart (OFF-04). Na akkoord een melding met project, fases, stappen en facturen
  (`sales/schermen.js:84-98`).
- **Routes, functie of taak:** `POST /api/offertes/:id/status` met `status: 'akkoord'` (`sales.mjs:1161`); `statusWissel` (`sales.mjs:240`).
- **Regels:**
  - bewijs van minstens drie tekens, of het besluit van de klant op de webpagina (de tekst komt van de server) (`sales.mjs:246-248`,
    `sales.mjs:269`);
  - `streefdatum` optioneel als JJJJ-MM-DD (`sales.mjs:249-250`);
  - project: een gekozen lopend project van deze klant, anders precies één lopend project met dezelfde naam zonder offerte (`zelfdeProject`),
    anders een nieuw project op vaste prijs met de taken uit de vaste lijst en anders de eerste actieve taak (`sales.mjs:287-313`); de fases
    alleen als het project nog geen fases heeft (`sales.mjs:301`, `sales.mjs:317`); audit `project.hergebruikt` of `project.aangemaakt`
    (`sales.mjs:300`, `sales.mjs:313`); de taaknamen staan hard in de code (`sales.mjs:308`);
  - Care: als de projectsoort `care` is of, zonder keuze, de offerte een Care-offerte is (soort care, of een `CARE-PAKKET-` in de calculatie)
    (`sales.mjs:233`, `sales.mjs:253`); met gegevens uit het venster maakt `careContract` het contract en zet techneut en aanspreekvorm;
    zonder gegevens (de koppeling) komt er `care: { afmaken: true }` (`sales.mjs:322-330`); aanspreekvorm je, u of en (`sales.mjs:234`,
    `sales.mjs:255`);
  - termijnfacturen: zie OFF-23 (`sales.mjs:331-336`);
  - inkooptaken achter een savepoint: een fout draait alleen de taken terug en het akkoord gaat door (`sales.mjs:337-343`);
  - geen nieuwe versie na akkoord (`toets.mjs:1464`).
- **Gegevens:** schrijft `offerte`, `offerte_versie`, `project`, `project_taak`, `care_contract`, `factuur`, `factuur_regel`; leest `project`,
  `projectfase`, `taak`, `gebruiker`, `rol_permissie`; via andere modules de fases en inkooptaken.
- **Toets:** `toets.mjs:1448-1464`, `toets.mjs:3047` (Care-contract bij akkoord), `offertestatus-toets.mjs`.
- **Zekerheid:** `[gecontroleerd]` voor `sales.mjs`; `bijAkkoord`, `careContract` en `maakInkooptaken` zijn niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Akkoord in `statusWissel`, `isCareOfferte` | `sales.mjs:243`, `sales.mjs:287`, `sales.mjs:233` |
| `akkoordVenster`, `standaardSoort` | `sales/schermen.js:196`, `offertestatus.js:24` |
| `bijAkkoord`, `careContract`, `maakInkooptaken` (andere modules) | `server.mjs:923-924`, `orders/inkooptaken.mjs` |
