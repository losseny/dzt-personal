# CHT-12 Een jaar bewaren: oude berichten opruimen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** berichten ouder dan een jaar worden gewist, met hun reacties en antwoorden.
- **Stand in v1:** aan; geen vlag.
- **Wie:** geen rol: het gebeurt bij het schrijven van een bericht door wie dan ook.
- **Schermen:** geen; het scherm noemt de termijn ("Berichten blijven een jaar staan", `werk/scherm.js:4562`).
- **Routes, functie of taak:** in `POST /api/chat/:id` na het plaatsen van een bericht (`chat/routes.mjs:294-299`); de toestand staat in `chatOpruimen` (`chat/routes.mjs:30-31`).
- **Regels:**
  - Alleen als het laatste opruimen in dit proces meer dan 3600e3 ms geleden is (`chat/routes.mjs:296-297`).
  - Wist alle berichten van alle gesprekken met `gemaakt` ouder dan een jaar (`chat/routes.mjs:298`).
  - Reacties en antwoorden gaan mee via `ON DELETE CASCADE` (`migraties/1439-chat-slack.sql:7`, `migraties/1439-chat-slack.sql:11`).
  - Er is geen achtergrondtaak: schrijft niemand, dan wordt er niets gewist (`chat/routes.mjs:294-295`).
  - Gesprekken zonder berichten, `chat_lid`, de inbox-regels en `scherm_sessie` worden niet opgeruimd (`chat/routes.mjs:298` wist alleen `chat_bericht`).
  - De leesroute voor Claude filtert zelf op een jaar (`chat/routes.mjs:235`, `chat/routes.mjs:250`).
- **Gegevens:** wist uit `chat_bericht` en daarmee `chat_reactie`.
- **Toets:** `chat/toets.mjs:306-311`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `chatOpruimen`, het opruimen | `chat/routes.mjs:31`, `chat/routes.mjs:296` |
