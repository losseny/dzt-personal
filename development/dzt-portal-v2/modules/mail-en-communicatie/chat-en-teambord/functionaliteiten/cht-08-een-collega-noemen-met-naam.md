# CHT-08 Een collega noemen met @naam

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie in een bericht met @voornaam genoemd wordt en lid is van het gesprek, krijgt een eigen melding "noemt je in" in de inbox, zonder de tekst.
- **Stand in v1:** aan.
- **Wie:** leden van het gesprek; wie geen lid is, krijgt niets (`migraties/1207-chat-noemen.sql:10-11`).
- **Schermen:** geen eigen scherm; de melding staat in de inbox en in het chatvenster van het berichtencentrum (`inbox/inbox.js:56-60`, module `zoeken-en-inbox`).
- **Routes, functie of taak:** in de trigger `chat_bericht_inbox` (`migraties/1207-chat-noemen.sql:10-13`), met `inbox_genoemd` en `inbox_meld` uit `migraties/1080-inbox.sql:25-34`.
- **Regels:**
  - `inbox_genoemd` zoekt `@` gevolgd door letters en vergelijkt dat zonder hoofdletters met de voornaam van actieve accounts die geen agent zijn (`migraties/1080-inbox.sql:32-34`).
  - De schrijver zelf telt niet (`migraties/1207-chat-noemen.sql:11`).
  - Titel "<naam> noemt je in "<groep>"" of "noemt je in de chat"; soort `genoemd`; sleutel `chatnoem:<gesprek>:<bericht>`, dus één regel per bericht (`migraties/1207-chat-noemen.sql:12-13`).
  - `inbox_meld` maakt geen regel bij een bestaande sleutel en niet voor `inbox_ik()` (`migraties/1080-inbox.sql:25-29`).
  - Lezen in het gesprek zet deze regels tot en met het gelezen bericht op gelezen (CHT-06, `chat/routes.mjs:263-265`).
  - Twee collega's met dezelfde voornaam worden allebei genoemd: de vergelijking is alleen op voornaam (`migraties/1080-inbox.sql:33-34`) `[gecontroleerd]`.
- **Gegevens:** schrijft `inbox`; leest `gebruiker`, `chat_lid`.
- **Toets:** `chat/toets.mjs:79`; heen, terug en weer heen van de migratie: `chat/toets.mjs:318`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Noemen in de trigger | `migraties/1207-chat-noemen.sql:10` |
| `inbox_genoemd`, `inbox_meld` | `migraties/1080-inbox.sql:32`, `migraties/1080-inbox.sql:25` |
| Terugdraaien | `migraties/terug/1207-chat-noemen.sql` |
