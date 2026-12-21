# CHT-07 Melding in de inbox bij een nieuw bericht

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elk nieuw bericht krijgt elk ander lid één regel in de inbox per gesprek, met wie schreef en zonder de tekst; een nieuw bericht zet die regel weer bovenaan en op ongelezen.
- **Stand in v1:** aan.
- **Wie:** elk ander lid dat actief is en niet de rol `agent` heeft (`migraties/1207-chat-noemen.sql:17-18`).
- **Schermen:** geen scherm in deze module; de regel staat in de inbox en het berichtencentrum (module `zoeken-en-inbox`) en opent `#chat/<gesprek>` in de app `service`.
- **Routes, functie of taak:** de trigger `chat_bericht_inbox` na elke `INSERT` op `chat_bericht` (`migraties/1081-chat.sql:30-42`, vervangen in `migraties/1207-chat-noemen.sql:6-21`).
- **Regels:**
  - Soort `chat` (toegevoegd aan de CHECK van `inbox` in `migraties/1081-chat.sql:29`).
  - Titel "Bericht in <groep>" of, zonder naam, "Bericht van <naam>"; `door` is de naam van de schrijver; sleutel `chat:<gesprek>` (`migraties/1207-chat-noemen.sql:15-16`).
  - Bestaat de regel al, dan worden `gemaakt` en `door` bijgewerkt en `gelezen` leeg (`migraties/1207-chat-noemen.sql:19`).
  - Wie in dit bericht met @naam genoemd wordt, krijgt de regel `genoemd` in plaats van deze (`migraties/1207-chat-noemen.sql:18`; CHT-08).
  - Een antwoord in een draadje en het vaste bericht van scherm delen zijn ook berichten en melden dus ook (`migraties/1439-chat-slack.sql:3-4`, `chat/routes.mjs:127-128`).
  - De chat zelf stuurt geen push (`teambord/routes.mjs:13`); zie CHT-23 en CHT-24 voor de uitzonderingen.
- **Gegevens:** schrijft `inbox`, `chat_gesprek.laatste`, `chat_lid.gelezen_tot`.
- **Toets:** `chat/toets.mjs:47`, `chat/toets.mjs:65`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `chat_bericht_inbox` (huidige vorm) | `migraties/1207-chat-noemen.sql:6` |
| De trigger | `migraties/1081-chat.sql:42` |
