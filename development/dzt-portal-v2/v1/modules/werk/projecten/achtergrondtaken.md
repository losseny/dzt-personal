# Projecten: achtergrondtaken

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `projecttaken-notion` | regel | `60_000` | Elke ronde de gewijzigde projecttaken naar Notion, elke vijfde ronde ook terug; alleen met de vlag `projecttaken.notion`, de sleutel `notion-cc` en een database in `projecttaak_notion` (PRJ-33) | `server.mjs:2065-2081`, `werk/projecttaken.mjs:332-341` |
| `projectnotitie` | ai | `2 * 60e3` | De oudste wachtende projectnotitie door het model laten verwerken; ook gewekt door de routes na hun commit (`wekNa`). Bij het starten gaan notities op `bezig` terug naar `wacht`. Staat in het blok dat niet draait als `UREN_PG` gezet is (PRJ-46) | `server.mjs:2297-2304`, `server.mjs:2262`, `werk/projectnotitie.mjs:70-89` |
| `project-auto` | regel | `3600e3` | De agenda van de eigenaar lezen en uitvoerdatum en uitvoerder zetten of vragen, volgens `project_auto` (uit, schaduw, aan). Zonder actief account van de eigenaar: `geen_eigenaar`. Zelfde blok als hierboven (PRJ-39) | `server.mjs:2363-2370`, `werk/projectauto.mjs:332-357` |

**Verplaatst (21 december 2026):** de taak `werk-overdracht` (`server.mjs:2155-2159`, `werk/overleg.mjs:89-134`) hoort met `werk/overleg.mjs` sinds het besluit van Losseny van 21 december 2026 bij Service; zie [achtergrondtaken van Service](../service/achtergrondtaken.md) en SVC-64.

Niet in deze module maar met gevolgen voor het projectlog: `mail-projectlog` (`server.mjs:1879-1882`, module Mail naar werk) schrijft regels die de eigenaar met PRJ-45 ongedaan kan maken.
