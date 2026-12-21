# CAR-01 Care-contracten lezen met verbruik en te factureren

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van alle Care-contracten met klant, project, bedrag, inbegrepen uren, looptijd en contactgegevens; per contract het verbruik in de lopende periode en wat er te factureren is (begonnen termijnen zonder factuur, meerwerk in minuten, periodes waarvan het meerwerk wacht op goedkeuring).
- **Stand in v1:** aan; geen flag in de route (`care.mjs:122-138`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`care.mjs:71`, `care.mjs:123`). Rechten die met `factuur.` beginnen blijven alleen bij het account van de eigenaar (`server.mjs:322`, `server.mjs:524`). Op de host van het portaal staat de route in de lijst van de eigenaar (`server.mjs:300`).
- **Schermen:** Sales, Facturen, sectie Care-contracten (`sales/schermen.js:1478`, `sales/schermen.js:1547`, `sales/schermen.js:1830-1853`): per contract een balk van het verbruik, wat er boven de bundel valt, wat op goedkeuring wacht, het aantal termijnen en het meerwerk. Sales, Geld (`sales/schermen.js:1048`). Open: een rij "Care factureren" per contract met een termijn of meerwerk (`vandaag/open.mjs:397`, `vandaag/open.mjs:545`).
- **Routes, functie of taak:** `GET /api/care` (`care.mjs:122`); functies `periodes` (`care.mjs:23-30`), `verdeling` (`care.mjs:36-54`, CAR-07), `teFactureren` (`care.mjs:57-68`).
- **Regels:** "vandaag" is de datum in Europe/Amsterdam (`care.mjs:16`, `care.mjs:124`). De volgorde: eerst lopende contracten, dan op klantnaam (`care.mjs:129`). `huidig` is de laatste begonnen periode, alleen als die nog niet voorbij is (`care.mjs:131-132`); de lijst `meerwerk` wordt daarbij weggelaten. Een termijn telt als te factureren als er voor die periode geen niet-vrije `factuur_regel` met `care_van` is en de periode op of na `UREN_VANAF` begint (`care.mjs:58`, `care.mjs:61`). Meerwerk komt alleen uit afgelopen periodes die op of na `UREN_VANAF` eindigen; staat er in zo'n periode nog een uur open voor goedkeuring, dan gaat de periode naar `wacht` (`care.mjs:62-64`). `termijnen_cent` is het bedrag per periode maal het aantal open termijnen (`care.mjs:134`). `gefactureerd` zegt of er ooit een niet-vrije factuurregel voor het contract is (`care.mjs:128`).
- **Gegevens:** leest `care_contract`, `klant`, `project`, `factuur_regel`, `uur`, `taak`.
- **Toets:** `toets.mjs:836-880` (lijst, te factureren, 403 zonder recht), `toets.mjs:2960-2968`.
- **Zekerheid:** `[gecontroleerd]`; het scherm Geld (`sales/schermen.js:1045-1060`) is alleen op de aanroep gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/care'`, `teFactureren`, `periodes`, `PERIODE_NAAM` | `care.mjs:122`, `care.mjs:57`, `care.mjs:23`, `care.mjs:19` |
| `careSectie` (Facturen) | `sales/schermen.js:1830` |
