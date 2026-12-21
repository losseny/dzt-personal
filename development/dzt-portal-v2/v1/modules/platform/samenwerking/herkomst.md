# Samenwerking: herkomst

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten staan zo in de bron. Staat er niet bij wie: `[onbekend]`.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | Dennie | besluit | De vaste ontwikkelafspraken uit het bouwplan gelden voor deze repo | `CLAUDE.md:6`, `docs/DZT-Command-Center-Bouwplan-Claude-Code.md` |
| 14 oktober 2026 | Dennie | regel | Per commit alleen de toets van de eigen module; de hele keten één keer voor het samenvoegen; alleen werken in een eigen worktree | `CLAUDE.md:78-81` |
| 17 november 2026 | Dennie | gezegd | *"welke versie we nu draaien en een release note per keer als je een change maakt ... zodat als mensen morgenochtend inloggen, ze zien dat er weer aanpassingen zijn ... en ook zien dat er wat met hun feedback gebeurt"* | `releases/releases.mjs:2-3`, `migraties/1199-releases.sql:1-3`, `inbox/inbox.js:361-362` |
| 17 november 2026 | Dennie | gezegd | *"dan moet ik niet het op klaar kunnen zetten als ik op uitgevoerd heb gedrukt. Dan moet ik een soort van progressiebar zien"* (de voortgang van feedback, in dezelfde migratie) | `migraties/1199-releases.sql:3-4` |
| 17 november 2026 | `[onbekend]` | regel | Een release note bij elke uitrol die iets verandert voor een gebruiker, zonder klantnamen, techniek of privé | `CLAUDE.md:90-98` |
| 18 november 2026 | `[onbekend]` | waarneming | Een klantnaam botste met gewone woorden; sindsdien telt een klantnaam alleen als heel woord | `hulp.mjs:23-24`, `releases/toets.mjs:35` |
| 20 november 2026 | Dennie | gezegd | *"uitrollen bundelen ja maar dat mag dan 2x per dag"* (vaste uitrolmomenten) | `CLAUDE.md:82` |
| 1 december 2026 | Dennie | gezegd | Een uitrolmoment om 08:00 erbij | `CLAUDE.md:83-85`, `codex/publicatie.mjs:17` |
| 3 december 2026 | `[onbekend]` | besluit | De tool `wat_is_nieuw` in de groep portaal van de team-MCP | `urenmcp/mcp.mjs:505`, `CLAUDE.md:2719` |
| 15 december 2026 | Dennie | besluit | Codex draait lokaal op de pc (*"ja lokaal"*) en is eigenaar van de repository `dzt-style` (*"Ja 1 en 2"*) | `CLAUDE.md:121-122`, `docs/AI_COLLABORATION.md:3-5` |
| 15 december 2026 | `[onbekend]` | regel | `AGENTS.md` is bindend voor beide agents; Claude blijft eigenaar van `server.mjs` en de toetsketen | `CLAUDE.md:124-127` |
| 15 december 2026 | `[onbekend]` | regel | De vorm van de overdracht en het contract tussen frontend en backend | `docs/overdracht/README.md:1-4`, `docs/FRONTEND_BACKEND_CONTRACT.md:3-5` |
| 16 december 2026 | Dennie | gezegd | *"Realiseer een gecontroleerde publicatieroute waarmee Codex na mijn expliciete goedkeuring zelfstandig frontendwijzigingen kan publiceren. Behoud het productieslot, onafhankelijke review, toetsen, logging en terugval."* | `migraties/1506-codex-publicatie.sql:1-2`, `AGENTS.md:103` |
| 16 december 2026 | `[onbekend]` (een review) | waarneming | Zonder hernoemingen te tellen zou een hernoemd serverbestand als frontendbestand tellen; daarom vergelijkt de aanvraag zonder hernoemingen | `scripts/codex.mjs:44` |
| 16 december 2026 | `[onbekend]` (een review) | waarneming | Twee punten staan open voor de schakelaar aan mag: het goedkeurscherm staat in een bestand dat Codex zelf mag publiceren; Codex draait onder hetzelfde Windows-account als productie | `AGENTS.md:120-122` |
| 19 december 2026 | `[onbekend]`; Losseny leest na | regel | Het handboek voor een mens, eerste versie | `docs/handboek/README.md:3-4` |

Het plan van de publicatieroute en het analyseverslag van de samenwerking staan volgens de bron buiten de repo (`codex/publicatie.mjs:2`, `CLAUDE.md:121`) en zijn niet gelezen.
