# ASS-12 De status van een klant, offerte of mailgesprek

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een klant (naam of id), een offerte of een mailgesprek geeft de server een overzicht uit bestaande gegevens: de klant, zijn offertes, het mailgesprek met het laatste bericht, open todo's die erbij passen, wat er op Open wacht, de inkoop per project en per project in het projectenportaal de fase en de blokkades. Wat niet te lezen was staat in `niet`.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, ook via het agent-account (`scherm/routes.mjs:86`, `server.mjs:380`).
- **Schermen:** Command `#scherm?blok=project` (ASS-11); de tool `project_status` (ASS-34) en `concept_maken` en `todo_maken` gebruiken het ook (`mcp-tools.mjs:76`, `mcp-tools.mjs:149`, `mcp-tools.mjs:204`).
- **Routes, functie of taak:** `GET /api/project?klant=|thread=|offerte=` (`scherm/routes.mjs:85-143`).
- **Regels:**
  - Een van de drie is nodig; `klant` hooguit 100 tekens, `thread` volgens het id-patroon, `offerte` een getal (`scherm/routes.mjs:87-89`).
  - Een klant: alleen actief en nooit een eindklant (`via_klant_id` leeg); op id of op een deel van de naam; past meer dan één, dan 409 met hooguit vijf namen; geen treffer 404 (`scherm/routes.mjs:57-67`).
  - Een mailgesprek: op de uuid van DZT Mail, het Gmail-thread-id of een bericht-id, alleen in een mailbox waar de gebruiker bij mag; een privégesprek geeft 403; zonder mailmodule 404 (`scherm/routes.mjs:93-109`).
  - Een offerte van een eindklant wordt niet gevonden (`scherm/routes.mjs:113-114`).
  - Hooguit 10 offertes van de klant, de gevraagde eerst (`scherm/routes.mjs:117-118`).
  - Todo's en Open-rijen passen als het mailgesprek hetzelfde is of de klantnaam als heel woord in de titel staat; Open-rijen die privé of reis zijn vallen weg; hooguit 8 rijen (`scherm/routes.mjs:120-127`).
  - Todo's, Open en het klantprofiel worden in het proces gelezen met de rechten van de aanvrager (`scherm/routes.mjs:122-123`, `server.mjs:638`). Een fout daarbij komt in `niet` en alleen de foutcode in het log (`scherm/routes.mjs:69`).
  - De inkoop: per gekoppeld Notion-project eenmaal per issue, gesorteerd met `inkoopOrde`; niet gelezen of niet zichtbaar komt als `inkoop` in `niet` (`scherm/routes.mjs:128-135`).
  - De projecten: is het klantprofiel niet gelezen of staat `rechten.werk` daarin niet op waar, dan `projecten` in `niet`; volgens het commentaar is dat zonder `werk.gebruiken`, met de vlag uit of bij een leesfout (`scherm/routes.mjs:136-139`). De projecten van eindklanten van een integrator komen mee (`scherm/routes.mjs:140-141`).
- **Gegevens:** leest `klant`, `offerte`, `mail_threads`, `mail_messages`, `mailbox_grants`; via andere routes de todo's, Open en het klantprofiel.
- **Toets:** `scherm/toets.mjs:112` (de inkoop uit het klantprofiel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/project'`, `zoekKlant`, `stil` | `scherm/routes.mjs:85`, `scherm/routes.mjs:57`, `scherm/routes.mjs:69` |
| `priveGesprek`, `inkoopOrde` (andere modules) | `scherm/routes.mjs:21-22` |
