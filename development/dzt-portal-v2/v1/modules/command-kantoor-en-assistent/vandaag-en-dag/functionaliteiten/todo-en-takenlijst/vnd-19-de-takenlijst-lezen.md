# VND-19 De takenlijst lezen

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** al het open werk van de gebruiker onder elkaar: tickets, projecttaken en dev-items; voor de eigenaar ook zijn zakelijke to-do's van vandaag en deze week. Per regel een link naar de juiste plek. Voor de eigenaar ook de volgende afspraak.
- **Stand in v1:** aan, regel zonder AI (`vandaag/takenlijst.mjs:1-9`).
- **Wie:** wie `werk.gebruiken` of `werk.eigen` heeft en geen agent is, anders 404 (`vandaag/takenlijst.mjs:46`). De to-do's alleen voor de eigenaar (`vandaag/takenlijst.mjs:45`, `vandaag/takenlijst.mjs:48`).
- **Schermen:** de pagina Mijn taken `/tekst` ([VND-21](vnd-21-de-pagina-mijn-taken.md)); MCP `takenlijst_lezen` in de Team-MCP (`urenmcp/mcp.mjs:1126-1130`). Op het portaal toegestaan via `PORTAAL_PAD` (`server.mjs:267`).
- **Routes, functie of taak:** `GET /api/takenlijst` (`vandaag/takenlijst.mjs:57`); `takenlijst` (`vandaag/takenlijst.mjs:22`), `linkVan` (`vandaag/takenlijst.mjs:19`).
- **Regels:**
  - Bronnen: `GET /api/mijnwerk` en voor de eigenaar `GET /api/todo` (`vandaag/takenlijst.mjs:48`).
  - To-do's alleen met status Today of ThisWeek en een zakelijk domein (DZT, Sales, Finance of leeg) (`vandaag/takenlijst.mjs:13`, `vandaag/takenlijst.mjs:31-32`).
  - Volgorde: te laat, vandaag, een collega wacht, urgent, de rest (`vandaag/takenlijst.mjs:34-40`). Prio 1 tot 4; onbekend telt als 3 (`vandaag/takenlijst.mjs:38`).
  - Link: ticket en dev-item naar Werk, projecttaak naar het project (zonder `werk.gebruiken` naar Mijn werk), to-do naar het gesprek in Command of de to-do-lijst (`vandaag/takenlijst.mjs:16-20`).
  - De volgende afspraak uit `GET /api/open?stil`, niet als hij privé is (`vandaag/takenlijst.mjs:59-61`).
- **Gegevens:** leest `mail_threads` (`vandaag/takenlijst.mjs:50`).
- **Toets:** `vandaag/takenlijst.mjs:90-116` (`node vandaag/takenlijst.mjs toets`); in de keten `[onbekend]` ([inventaris/toetsen.md](../../../../../inventaris/toetsen.md), regel 174).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `takenlijst`, `linkVan`, `maakTakenlijstRoutes` | `vandaag/takenlijst.mjs:19-88` |
| Aansluiting | `server.mjs:938` |
