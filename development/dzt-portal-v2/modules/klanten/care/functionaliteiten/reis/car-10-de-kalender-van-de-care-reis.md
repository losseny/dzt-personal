# CAR-10 De kalender van de Care-reis

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de gegevens van een contract volgen vaste momenten met een vaste sleutel: welkomstmail, onboarding, achter de schermen, "Draait Neryx al?", een termijn per periode, elk kwartaal een Health Check en onderhoud, het verlopen van het certificaat, het einde van de proef, kerst en elk jaar Care. Per moment één actie: een mail, een ticket of een rij op Open.
- **Stand in v1:** aan als rekenregel; wat ermee gebeurt hangt af van CAR-11. `[gecontroleerd]`.
- **Wie:** geen recht; puur rekenwerk zonder I/O (`care/reis.mjs:2`).
- **Schermen:** geen eigen scherm; de uitkomst staat op de klantkaart (CAR-15).
- **Routes, functie of taak:** `kalender` (`care/reis.mjs:37-59`), `teDoen` (`care/reis.mjs:65-66`), `SOORTEN` (`care/reis.mjs:19-31`).
- **Regels:** acties per soort: `welkom`, `achterschermen` en `proef` zijn een mail; `onboarding` (prioriteit 2), `onderhoud` (3) en `certificaat` (2) een ticket; `neryx`, `factuur`, `health`, `kerst` en `jubileum` een rij op Open (`care/reis.mjs:19-31`). Planning: welkom en onboarding op `van`; achter de schermen 7 dagen later; Neryx 14 dagen later; een termijn op het begin van elke periode; Health Check en onderhoud op het begin van elk kwartaal na het eerste; het certificaat 30 dagen voor de verloopdatum, of op de startdag als dat eerder valt en het certificaat pas daarna verloopt; de proef 15 dagen voor het einde; kerst op 1 november als het contract op 1 december nog loopt; elk jaar Care op de jaardag van de start (`care/reis.mjs:40-57`). Een moment vóór de start of na het einde bestaat niet (`care/reis.mjs:38-39`). `teDoen` neemt wat vandaag of in de afgelopen 14 dagen gepland is, behalve het certificaat: dat blijft zolang het certificaat niet verlopen is (`care/reis.mjs:65-66`). `plusMaanden` klemt hier de dag op de laatste dag van een kortere maand (`care/reis.mjs:14`).
- **Gegevens:** geen.
- **Toets:** `care/toets.mjs:9-27` (kalender en inhaalgrens).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kalender`, `teDoen`, `SOORTEN` | `care/reis.mjs:37`, `care/reis.mjs:65`, `care/reis.mjs:19` |
