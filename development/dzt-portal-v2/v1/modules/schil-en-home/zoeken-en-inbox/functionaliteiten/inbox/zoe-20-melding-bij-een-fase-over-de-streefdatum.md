# ZOE-20 Melding bij een fase over de streefdatum

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de leider van een project krijgt een melding als een fase van zijn project over de streefdatum is. Dit is tijd en geen wijziging; daarom doet een achtergrondtaak het en geen trigger (`migraties/1105-inbox-breed.sql:110-111`).
- **Stand in v1:** aan.
- **Wie:** het systeem; de ontvanger is `project.leider_id`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de achtergrondtaak `inbox-fases`, elk uur (`server.mjs:2219`), die de databasefunctie `inbox_fases_laat()` aanroept (`migraties/1105-inbox-breed.sql:113-118`).
- **Regels:**
  - Alleen fases die niet af zijn (`af_op IS NULL`) met een streefdatum voor vandaag, in een project dat niet is afgerond, niet on hold staat en een leider heeft (`migraties/1105-inbox-breed.sql:117`).
  - De titel is "Fase <nummer> van <project> is over de streefdatum"; `door` is leeg; de app is `projecten`; het pad is `#project/<project>` (`migraties/1105-inbox-breed.sql:114`).
  - De sleutel is `faselaat:<fase>:<streefdatum>`: één regel per fase en streefdatum. Schuift de datum op en verloopt hij opnieuw, dan komt er een nieuwe regel (`migraties/1105-inbox-breed.sql:111`, `migraties/1105-inbox-breed.sql:115`).
  - De taak geeft de uitkomst `ok` terug (`server.mjs:2219`). De soort van de taak is `regel` (`achtergrond.mjs:47`).
- **Gegevens:** leest `projectfase`, `project`; schrijft `inbox`.
- **Toets:** `inbox/toets.mjs` (regel 244).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('inbox-fases', 3600e3, …)` | `server.mjs:2219` |
| `inbox_fases_laat` | `migraties/1105-inbox-breed.sql:113` |
| Soort van de taak | `achtergrond.mjs:47` |
