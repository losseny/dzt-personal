# KTM-36 De motor: wachtrij en tik

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak in het serverproces haalt elke seconde het oudste open item uit de wachtrij en verwerkt het: een chat, een Board-vraag, een AI-concept via DZT Mail, een conceptofferte of een prijsaanvraag. Elke minuut doet hij ook de meldronde (KTM-37, KTM-38).
- **Stand in v1:** achter de flag `kantoor.motor` (beginwaarde false, `migraties/201-kantoor.sql:61`; `kantoor/motor.mjs:1192`). Start niet als `UREN_PG` gezet is (`kantoor/motor.mjs:1189`). `[gecontroleerd]` Of de flag in productie aan staat: `[onbekend]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm; de stand van de taak staat in Instellingen › Achtergrond (`kantoor/motor.mjs:809-810`; module Platform).
- **Routes, functie of taak:** taak `kantoor` via `elke('kantoor', 1000, lus)` (`kantoor/motor.mjs:1207`), gestart in `server.mjs:1816`; `startKantoor` (`kantoor/motor.mjs:1188-1218`); `kantoorTik` (`kantoor/motor.mjs:812-1025`).
- **Regels:** per ronde hooguit vijf items en stoppen als er niets is, iets later moet of een onderzoek klaar is (`kantoor/motor.mjs:1194-1198`). Een onderzoek komt achteraan in de wachtrij (`kantoor/motor.mjs:813-815`). Een item met `niet_voor` in de toekomst wacht (`kantoor/motor.mjs:815`). Na verwerken gaat het item uit `kantoor_open` (`kantoor/motor.mjs:817`, `kantoor/motor.mjs:1018`). De wachtrij staat in de database, dus hervatbaar na een herstart (`kantoor/motor.mjs:4`). De rechten, lessen en kennis worden per item gelezen (`kantoor/motor.mjs:884-897`). Een modelfout of de daglimiet wordt de stand van de ronde (`kantoor/motor.mjs:1196`). Per beantwoorde chat een meting in het log: wachttijd, init, eerste woorden, klaar en tokens, alleen getallen (`kantoor/motor.mjs:1020-1023`). Het register `elke` voorkomt dat twee rondes tegelijk lopen (`kantoor/motor.mjs:1186`). In het log nooit een prompt of antwoord (`kantoor/motor.mjs:11`).
- **Gegevens:** leest en wist `kantoor_open`; schrijft `kantoor_bericht`, `kantoor_teller`.
- **Toets:** `kantoor/toets.mjs:361`, `kantoor/toets.mjs:378`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `startKantoor`, `kantoorTik`, `lus`, `modelStand`, de aanroep in `server.mjs` | `kantoor/motor.mjs:1188`, `kantoor/motor.mjs:812`, `kantoor/motor.mjs:1191`, `kantoor/motor.mjs:810`, `server.mjs:1816` |
