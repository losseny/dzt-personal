# ZOE-14 Oude regels opruimen na 30 dagen

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem wist regels van een gebruiker die langer dan 30 dagen gelezen of weggeveegd zijn.
- **Stand in v1:** aan.
- **Wie:** het systeem, per gebruiker, alleen diens eigen regels.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** het slot van `POST /api/inbox` in de tak die op gelezen zet (`inbox/routes.mjs:66`). Er is geen achtergrondtaak voor.
- **Regels:**
  - Gewist worden de eigen regels met `gelezen` of `weg` ouder dan 30 dagen (`inbox/routes.mjs:66`).
  - Het wissen loopt alleen mee als de gebruiker een melding of alles op gelezen zet. De takken voor wegvegen, terugzetten, alles weg en alles terug keren eerder terug (`inbox/routes.mjs:48`, `inbox/routes.mjs:53`, `inbox/routes.mjs:61`).
  - Een ongelezen regel die niet is weggeveegd, wordt nooit gewist (`inbox/routes.mjs:66`).
  - Wordt een account verwijderd, dan gaan zijn regels mee: `ON DELETE CASCADE` op `gebruiker_id` (`migraties/1080-inbox.sql:7`).
- **Gegevens:** wist rijen uit `inbox`.
- **Toets:** `inbox/toets.mjs` (regel 152).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het wissen | `inbox/routes.mjs:66` |
| Bedoeling in de kop | `inbox/routes.mjs:3`, `migraties/1195-inbox-weg.sql:2` |
