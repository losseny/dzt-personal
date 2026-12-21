# CHT-09 Reageren met een emoji

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een bericht reageren met een emoji uit een vaste set of je eigen reactie weer weghalen; bij elk bericht zie je per emoji het aantal en wie.
- **Stand in v1:** aan.
- **Wie:** lid van het gesprek.
- **Schermen:** de knop "Reageer met een emoji", de kiezer en de rij reacties onder een bericht (`werk/scherm.js:4478-4491`, `werk/scherm.js:4498-4499`); op de telefoon verschijnen de knoppen na een tik op het bericht (`werk/scherm.js:4503-4509`).
- **Routes, functie of taak:** `POST /api/chat/:id` met `{ reactie: { bericht, emoji, aan } }` (`chat/routes.mjs:278-285`); de reacties komen mee in `GET /api/chat/:id` via `verrijk` (`chat/routes.mjs:81-96`).
- **Regels:**
  - Het verzoek bevat alleen `reactie`; `bericht` is een id, `emoji` staat in `EMOJI`, `aan` is waar of onwaar (`chat/routes.mjs:280`).
  - De set `EMOJI` heeft zeven tekens (`chat/routes.mjs:27`); de database heeft dezelfde set in een CHECK (`migraties/1439-chat-slack.sql:13`). De tekens zelf zijn hier niet overgenomen.
  - Het bericht moet in dit gesprek staan, anders 404 (`chat/routes.mjs:281`).
  - Per persoon per bericht per emoji één reactie: aan voegt toe zonder fout bij een dubbele, uit wist alleen je eigen (`chat/routes.mjs:282-283`, `migraties/1439-chat-slack.sql:15`).
  - Geen melding en geen audit (`chat/routes.mjs:277`, `chat/routes.mjs:282-284`).
  - In `GET`: per emoji het aantal, of jij erbij zit en de voornamen in volgorde van reageren (`chat/routes.mjs:85-88`).
  - Een reactie gaat mee weg als het bericht wordt opgeruimd (`migraties/1439-chat-slack.sql:11`).
- **Gegevens:** schrijft `chat_reactie`; leest `chat_bericht`, `gebruiker`.
- **Toets:** `chat/toets.mjs:270`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `EMOJI`, de reactie in de route | `chat/routes.mjs:27`, `chat/routes.mjs:278` |
| `reactieRij`, `kiezer`, `zetReactie` | `werk/scherm.js:4478`, `werk/scherm.js:4486`, `werk/scherm.js:4483` |
