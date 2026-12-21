# CHT-10 Draadjes

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een bericht antwoorden in een draadje van één laag; het draadje opent naast het gesprek of over het scherm.
- **Stand in v1:** aan.
- **Wie:** lid van het gesprek.
- **Schermen:** de knop "Antwoord in een draadje" en de knop met het aantal antwoorden bij een bericht; het paneel Draadje met een eigen schrijfvak (`werk/scherm.js:4480-4481`, `werk/scherm.js:4500`, `werk/scherm.js:4598-4621`).
- **Routes, functie of taak:** `POST /api/chat/:id` met `{ tekst, ouder }` (`chat/routes.mjs:289-292`); `GET /api/chat/:id?draad=<bericht>` met of zonder `na` (`chat/routes.mjs:195-202`).
- **Regels:**
  - `ouder` moet een bericht in hetzelfde gesprek zijn dat zelf geen antwoord is; anders 400 (`chat/routes.mjs:290-291`).
  - Een antwoord is een gewoon bericht met `ouder_id`: inbox, @naam en gelezen werken zoals bij elk bericht (`migraties/1439-chat-slack.sql:3-4`, `migraties/1439-chat-slack.sql:7`).
  - De hoofdlijst toont alleen berichten zonder `ouder_id` (`chat/routes.mjs:197`).
  - `?draad=` geeft het bericht en zijn antwoorden, hooguit 200, met `typt`; met `na` ook `stand`. Bestaat het bericht niet als hoofdbericht in dit gesprek, dan 404 (`chat/routes.mjs:196`, `chat/routes.mjs:202`).
  - Bij elk hoofdbericht het aantal antwoorden en bij antwoorden het laatste moment en de voornamen van wie antwoordde (`chat/routes.mjs:89-95`).
  - Eén draadje tegelijk open; het ververst mee met het gesprek (`werk/scherm.js:4598-4600`, `werk/scherm.js:4643-4646`).
  - Wordt een hoofdbericht opgeruimd, dan gaan zijn antwoorden mee (`migraties/1439-chat-slack.sql:7`).
- **Gegevens:** schrijft en leest `chat_bericht`.
- **Toets:** `chat/toets.mjs:270`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ZICHT`, `draad` in de route | `chat/routes.mjs:197`, `chat/routes.mjs:195` |
| `openDraad`, `sluitDraad` | `werk/scherm.js:4609`, `werk/scherm.js:4601` |
| Terugdraaien | `migraties/terug/1439-chat-slack.sql` |
