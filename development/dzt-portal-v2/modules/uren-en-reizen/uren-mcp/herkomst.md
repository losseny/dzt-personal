# Uren-MCP: herkomst

**Module:** [Uren-MCP](uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Namen staan hier zoals in de bron. Een citaat staat er alleen als het in de bron staat. De namen van klanten in de bronnen zijn niet overgenomen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 4 november 2026 | Dennie | besluit | *"Ja, bouw de team-MCP voor uren: eigen login, alleen eigen open week, herkenbaar als via Claude."* | `urenmcp/mcp.mjs:2`; `migraties/1111-uren-mcp.sql:1-2`; `CLAUDE.md:2650` (sectie "Team-MCP voor uren (4 nov 2026)") |
| 4 november 2026 | Dennie | besluit | Eén koppeling met drie groepen naast uren: *"Ja, tickets en taken, zodat ze vanaf dit systeem ook een overzicht krijgen. maar ook kennis kunnen toevoegen, ik wil offertes kunnen aanmaken."* | `urenmcp/mcp.mjs:16-17`; `migraties/1112-mcp-groepen.sql:1-2` |
| 4 november 2026 | `[onbekend]` | regel | De vlag `uren.mcp` begint uit; "Dennie zet hem aan na de proef" | `migraties/1111-uren-mcp.sql:7` |
| 16 november 2026 | Dennie | besluit | Het nieuwe adres: *"maak er dan portal-mcp.dztechnologies.dev van"*, *"uren slaat nergens meer op"*; het oude adres blijft tot iedereen is overgezet | `server.mjs:271-272` |
| 16 november 2026 | Dennie | gevraagd | *"taak_aanmaken accepteert ook een lijst ... en een projectnaam of klantnaam naast project_id"* | `urenmcp/mcp.mjs:832-833` |
| 16 november 2026 | Dennie | besluit | Projecttaken in het portaal en via Claude: *"Taken per project wil ik voortaan in de Command Center hebben ... Claude op mijn Mac moet daar ook taken in kunnen zetten"*, *"Ja, volgens advies"* | `CLAUDE.md:2639-2640` `[alleen documentatie]` |
| 17 november 2026 | Dennie | besluit | Limieten per persoon: *"2 akkoord"* op taken 1.000 per dag, tickets 200 per dag en 200 per aanroep | `urenmcp/limieten.mjs:2`; `migraties/1190-mcp-limieten.sql:1` |
| 17 november 2026 | `[onbekend]` | regel | Weghalen kan via Claude niet: "verwijderen doet alleen Dennie" | `urenmcp/mcp.mjs:11`; `urenmcp/toets.mjs:126` |
| 17 november 2026 | `[onbekend]` | regel | Tellen en schrijven onder één slot per persoon: "een hard plafond, ook bij gelijktijdige aanroepen" | `urenmcp/mcp.mjs:144`, `urenmcp/mcp.mjs:216` |
| 17 november 2026 | `[onbekend]` | regel | Documenten per project en het projectlog via Claude (pakket 1 en 2, migraties 1191 en 1192) | `urenmcp/mcp.mjs:701`, `urenmcp/mcp.mjs:793` |
| 18 november 2026 | `[onbekend]` | regel | `kennis_schrijven`: de kennisbank is leidend in PostgreSQL | `urenmcp/mcp.mjs:21`, `urenmcp/mcp.mjs:939-940` |
| 18 november 2026 | Dennie | besluit | `mcp.kennis` aan: *"Ja, aanzetten"*, gevraagd voor Jona, geldt voor het hele team | `CLAUDE.md:2685-2686` `[alleen documentatie]` |
| 19 november 2026 | Dennie | gevraagd | Reis via Claude: *"Of een importje kunnen doen vanuit Claude om die reisuren daarbij bij te houden"* | `urenmcp/mcp.mjs:373` |
| 19 november 2026 | `[onbekend]` | regel | Review: nooit privé bij een reis; een uur met een reis of rit verhuist niet via Claude | `urenmcp/mcp.mjs:383`, `urenmcp/mcp.mjs:406-407` |
| 20 november 2026 | `[onbekend]` | regel | De webofferte in twee stappen, omdat een bundel groter is dan 1 MB | `urenmcp/mcp.mjs:1006` |
| 24 november 2026 | Dennie | gevraagd | Mail met de eigen Claude: *"dat ze het portal ook kunnen verbinden met hun eigen claude om de mails in hun eigen style te kunnen maken"*, op het voorstel "Ja, bouwen" | `urenmcp/mcp.mjs:667-668` |
| 3 december 2026 | Dennie | gevraagd | Vier groepen erbij: *"kijk even wat de MCP nu doet en maak het vollediger, automatische taken zitten der niet in voor het team, alleen voor mij"* | `urenmcp/mcp.mjs:23-24`; `migraties/1342-mcp-groepen-team.sql:1-2` |
| 3 december 2026 | Dennie | besluit | De groep stijl: *"de dzt-style die in de github staat ook te kunnen oproepen ... documenten maken etc in dezelfde format"*, *"ja bouw het volgens advies"* | `urenmcp/mcp.mjs:36-37`; `migraties/1340-mcp-stijl.sql:1-3` |
| 3 december 2026 | Dennie | besluit | Beter zoeken in de kennisbank: *"vooral de kennisbank zou top zijn"*, *"ja begin met 1, beter zoeken in de kennisbank"* | `urenmcp/kenniszoek.mjs:2-3` |
| 3 december 2026 | Dennie | besluit | Kennissuggesties bij een ticket of taak: *"ja doe punt 2 ook"* | `urenmcp/kenniszoek.mjs:130` |
| 3 december 2026 | Dennie | besluit | Wat aandacht vraagt: *"ja doe punt 3 ook"* | `urenmcp/kenniszoek.mjs:46` |
| 3 december 2026 | Claude | regel | De grenzen voor oud en mager: "de grenzen zijn een keuze van Claude" | `urenmcp/kenniszoek.mjs:46` |
| 4 december 2026 | `[onbekend]` | regel | Het Dev-bord: product, repo en link op een dev-item | `urenmcp/mcp.mjs:261`, `urenmcp/mcp.mjs:1156` |
| 7 december 2026 | Dennie | besluit | `feedback_geven` (melding 37): *"Goed idee"*; alleen aan de hoofdschakelaar | `urenmcp/mcp.mjs:512-513`, `urenmcp/mcp.mjs:71` |
| 7 december 2026 | Losseny | gevraagd | Melding 37 is volgens de documentatie van Losseny | `CLAUDE.md:2720` `[alleen documentatie]` |
| 11 december 2026 | `[onbekend]` | regel | "Geen servicecontract" als `let_op` bovenaan het antwoord | `urenmcp/mcp.mjs:257`, `urenmcp/mcp.mjs:1113` |
| 11 december 2026 | `[onbekend]` | regel | Inkooporders via de koppeling (migratie 1410) | `urenmcp/mcp.mjs:889` |
| 12 december 2026 | Dennie | gevraagd | Documentatie per project in lagen: *"als ik tegen Claude praat, nee ik wil het zo ... dat hij het dan makkelijk kan omzetten"* | `urenmcp/mcp.mjs:749-750` |
| 12 december 2026 | Dennie | gevraagd | Scripts bij een kennisartikel: *"Dat de scripts ook in de kennisbank te vinden zijn. En dat we dat eigenlijk offline kunnen nabootsen."* | `migraties/1415-kennis-bijlagen.sql:1-2` |
| 14 december 2026 | Dennie | gezegd | Korte antwoorden: *"database stijl"* | `urenmcp/mcp.mjs:1061` |
| 14 december 2026 | Dennie | besluit | `dashboard_lezen` ook voor het team: *"daarna ook voor het team aanzetten"* | `urenmcp/mcp.mjs:1120` |
| 14 december 2026 | Dennie | besluit | Een ticket naar Sales en een taak naar een ander project: *"wij bouwen die koppeling zelf, dus bouw het zo, dat je het wel kan"* | `urenmcp/mcp.mjs:584-585`, `urenmcp/mcp.mjs:875` |
| 15 december 2026 | Dennie | besluit | *"bouw klant zetten en uren op ticket in de koppeling"* | `urenmcp/mcp.mjs:341` |
| 16 december 2026 | Dennie | besluit | Factuurconcepten via de koppeling: *"ook even dat jij het wel mag doen voortaan"* | `urenmcp/mcp.mjs:34`; `migraties/1505-mcp-factuur.sql:1-2` (de klantnaam in die regel is niet overgenomen) |
| 17 december 2026 | `[onbekend]` | regel | `soort`: een ticket naar het Dev-bord of terug, alleen met `werk.beheren` | `urenmcp/mcp.mjs:1160` |
| 18 december 2026 | `[onbekend]` | regel | Uren per taak (melding 36): het veld `taak` in `uren_schrijven` | `urenmcp/mcp.mjs:344` |
| 18 december 2026 | `[onbekend]` | regel | Het tweede slot: de eigenaar is op dit adres een gewone medewerker als het slot aan staat | `server.mjs:1300` |
| 19 december 2026 | `[onbekend]` | regel | `klant_aanmaken`; je eigen concept lezen en vervangen; het geldslot op inkoopprijzen | `urenmcp/mcp.mjs:447`, `urenmcp/mcp.mjs:250`, `urenmcp/mcp.mjs:977` |
| 19 december 2026 | `[onbekend]` | gevraagd | Het volledige offertepakket "voor Edwin en Losseny" | `CLAUDE.md:2689` `[alleen documentatie]` |
| 20 december 2026 | `[onbekend]` | regel | De webversie alleen bij je eigen concept; de eigenaar bij elk concept | `urenmcp/mcp.mjs:1009` |
