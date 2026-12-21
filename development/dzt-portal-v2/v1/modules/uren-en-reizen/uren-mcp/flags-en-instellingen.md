# Uren-MCP: flags en instellingen

**Module:** [Uren-MCP](uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alle flags beginnen uit. Welke in productie aan staan, is `[onbekend]`; `CLAUDE.md:2685-2686` zegt dat `mcp.kennis` sinds 18 november 2026 aan staat `[alleen documentatie]`.

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `uren.mcp` | De hoofdschakelaar: uit weigert elke tool en geeft `groepen` niets terug. Ook de enige vlag van `feedback_geven` | false | `migraties/1111-uren-mcp.sql:8-9`; `urenmcp/mcp.mjs:60`, `urenmcp/mcp.mjs:124`, `urenmcp/mcp.mjs:129`, `urenmcp/mcp.mjs:423`, `urenmcp/mcp.mjs:71` |
| `mcp.werk` | De groep werk en de tools voor het team | false | `migraties/1112-mcp-groepen.sql:5`; `urenmcp/mcp.mjs:69` |
| `mcp.kennis` | De groep kennis en de kennissuggesties bij `werk_lezen` | false | `migraties/1112-mcp-groepen.sql:6`; `urenmcp/mcp.mjs:69`, `urenmcp/mcp.mjs:194` |
| `mcp.offerte` | De groep offerte | false | `migraties/1112-mcp-groepen.sql:7`; `urenmcp/mcp.mjs:69` |
| `mcp.klanten` | De groep klanten | false | `migraties/1342-mcp-groepen-team.sql:5`; `urenmcp/mcp.mjs:70` |
| `mcp.zoeken` | `dzt_zoeken` | false | `migraties/1342-mcp-groepen-team.sql:6`; `urenmcp/mcp.mjs:70` |
| `mcp.notities` | De groep notities | false | `migraties/1342-mcp-groepen-team.sql:7`; `urenmcp/mcp.mjs:70` |
| `mcp.portaal` | `wat_is_nieuw` en `mijn_meldingen` | false | `migraties/1342-mcp-groepen-team.sql:8`; `urenmcp/mcp.mjs:70` |
| `mcp.stijl` | De groep stijl | false | `migraties/1340-mcp-stijl.sql:36-37`; `urenmcp/mcp.mjs:70` |
| `mcp.factuur` | De groep factuur | false | `migraties/1505-mcp-factuur.sql:5-6`; `urenmcp/mcp.mjs:71` |
| `learning.kennis.bijlagen` | De drie bijlagetools, samen met `mcp.kennis`. De vlag is van Learning | false | `migraties/1415-kennis-bijlagen.sql:21-22`; `urenmcp/mcp.mjs:53`, `urenmcp/mcp.mjs:71`, `learning/kennis.mjs:245` |

Vlaggen van andere modules die een tool raken zonder dat deze module ze leest: `uren.reisrij` bij `reis_schrijven` (`urenmcp/mcp.mjs:374`, commentaar) en `projectdoc.punten` bij `documentatie_lezen` (`urenmcp/mcp.mjs:761`, tekst in het antwoord).

## Instellingen buiten de database

| Instelling | Wat | Vindplaats |
|---|---|---|
| `config.urenmcp_aud` | De AUD van de eigen Access-app; zonder waarde geeft het adres 503. De waarde is niet overgenomen | `server.mjs:1767`, `server.mjs:417`, `server.mjs:433` |
| `URENMCP`, `URENMCP_OUD` | De twee hosts van de koppeling | `server.mjs:273` |
| `APP`, `PORTAAL_APP` | De hosts in de links die tools teruggeven | `urenmcp/mcp.mjs:75`, `urenmcp/mcp.mjs:85` |
| `EIGENAAR_ADRES` | Het adres waarmee `isEigenaar` vergelijkt (niet overgenomen) | `urenmcp/mcp.mjs:80` |
| Het Cc-adres bij `ticket_mail_voorbereiden` | Hard in de code (niet overgenomen) | `urenmcp/mcp.mjs:685` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Schrijfacties op uren per persoon per dag | 200 (`MAX_PER_DAG`) | `urenmcp/mcp.mjs:68` |
| Regels per aanroep van `uren_schrijven` | 1 tot 200 | `urenmcp/mcp.mjs:336`, `urenmcp/mcp.mjs:1085` |
| Standaard limieten per persoon | `totaal` 3000, `taak_aanmaken` 1000, `taak_bijwerken` 1000, `ticket_maken` 200, `offerte_opstellen` 20, `per_aanroep` 200 | `urenmcp/limieten.mjs:8` |
| Harde grens van de limieten | `totaal` 6000, `taak_aanmaken` 2000, `taak_bijwerken` 2000, `ticket_maken` 400, `offerte_opstellen` 40, `per_aanroep` 400 | `urenmcp/limieten.mjs:9` |
| Nieuwe klanten per persoon per dag | 10 | `urenmcp/mcp.mjs:455` |
| Factuurconcepten per dag | 10 (`FACTUUR_PER_DAG`) | `urenmcp/mcp.mjs:84` |
| Verzoeken per gebruiker | 120 per 600.000 ms | `urenmcp/mcp.mjs:1526` |
| Grootte van een verzoek | 1.048.576 bytes | `urenmcp/mcp.mjs:1538` |
| Plekken en apparaten per aanroep | 1 tot 300 | `urenmcp/mcp.mjs:768` |
| Regels in een factuurconcept | 1 tot 30 | `urenmcp/mcp.mjs:614` |
| Onderdelen in een offerte | 1 tot 6 | `urenmcp/mcp.mjs:1370` |
| Kennis: oud | 365 dagen (`OUD_DAGEN`) | `urenmcp/kenniszoek.mjs:48` |
| Kennis: mager | minder dan 200 tekens (`MAGER_TEKENS`) | `urenmcp/kenniszoek.mjs:49` |
| Kennis: minimumscore van een suggestie | 5 (`SUGGESTIE_MIN`) | `urenmcp/kenniszoek.mjs:135` |
| Kennis: zoekwoorden per vraag | hooguit 12 | `urenmcp/kenniszoek.mjs:57` |
| Naam en versie van de MCP-server | `DZT`, `2.0.0` | `urenmcp/mcp.mjs:1543` |

Wat de module op het toestel bewaart: niets. De koppeling zelf staat in de instellingen van Claude bij de collega, buiten het portaal (`docs/uren-mcp.md:6-14`, `[alleen documentatie]`).
