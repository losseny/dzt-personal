# Learning: verschillen tussen documentatie en code

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `scripts/learning.mjs:4` en de gebruiksregel `scripts/learning.mjs:110`: `profiel <e-mail> <basis\|it\|dev\|lead>` | De opdracht `profiel` neemt alleen `it`, `dev` of `lead` aan; met `basis` valt hij in de gebruiksmelding (`scripts/learning.mjs:43`, `scripts/learning.mjs:109-112`) |
| `CLAUDE.md:2053`: Learning heeft de ? als `#hulp` (de uitleg opnieuw) | Er is geen scherm `#hulp`; Hulp en uitleg is een knop die een venster opent (`learning.js:220-247`, `learning.js:325-334`, `learning.js:362`) |
| Week 0, onderdeel systemen: "**Notion** is de kennisbank" (`learning/welkom.mjs:42`) | Sinds 18 november 2026 is `kennis_item` in PostgreSQL de bron en is Notion archief (`learning/kennis.mjs:6-8`, `migraties/1209-kennis-in-postgres.sql:1-4`) |
| Onboarding, punt toegang: "stagiair: alleen Learning" (`learning/welkom.mjs:85`); commentaar `migraties/961-learning.sql:17` | De rol stagiair heeft sinds migratie 991 ook `uur.eigen` en in de server zijn urenweek (`migraties/991-stagiair-uren.sql:8`, `server.mjs:325-337`) |
| `migraties/1008-kennisbank.sql:3-4`: een kopie om te lezen, elk uur ververst, wat uit Notion verdwijnt verdwijnt hier ook | Geen uurlijkse ronde meer; artikelen worden in Learning geschreven en blijven staan (`server.mjs:1938`, `learning/kennis.mjs:160-161`, `migraties/1209-kennis-in-postgres.sql:1-5`). De toelichting van de flag is in 1209 bijgewerkt (`migraties/1209-kennis-in-postgres.sql:27-28`) |
| Commentaar `learning/routes.mjs:7`: het agent-account alleen `GET /api/learningstatus` | Dat slot zit in de server (`server.mjs:385`); in `learning/routes.mjs` telt de agent in de poort als eigenaar en leest hij met de RLS van de eigenaar (`learning/routes.mjs:91`, `learning/routes.mjs:103`). Alleen de handelingen `beoordeel`, `vink`, `keurder` en enkele andere sluiten hem zelf uit |
| Commentaar `learning/kennis.mjs:12`: lezen en schrijven mag iedereen van het team die in Learning kan | De poort van de kennisbank vraagt alleen dat het geen agent is en dat de flags aan staan; geen profiel en geen rol (`learning/kennis.mjs:357`). Het menu van het portaal laat Learning weg voor finance, partner, marketing en klant (`dzt-schil.js:661`, `dzt-schil.js:684`) |
| `CLAUDE.md:2683`: de groep kennis van de team-MCP is voor iedereen behalve agent en finance | De routes van de kennisbank zelf kennen geen uitzondering voor finance (`learning/kennis.mjs:357`, `learning/kennis-aanpassen.mjs:141`); waar de team-MCP finance tegenhoudt, is niet gelezen `[onbekend]` |
| Commentaar `learning/stage.mjs:13`: de begeleider staat in Learning | De begeleider van de stage staat als tekst in de code (`learning/stage.mjs:84`), los van `learning.profiel.begeleider_id`; de PDF toont die tekst (`learning/stage.mjs:394`) |
| `urenmcp/mcp.mjs:1321`: `kennis_schrijven` kent acht soorten | De route kent tien soorten, met Snelantwoord en Beslisboom (`learning/kennis.mjs:170`) |

Niet als verschil gevonden in de gelezen secties: `CLAUDE.md` "Kennisbank in PostgreSQL" (`CLAUDE.md:1902-1920`) en de artikelen offline (`CLAUDE.md:2336-2348`) komen op de gelezen punten overeen met de code.
