# Notities: flags en instellingen

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `notitie.dossier` | De dossierronde | `true` | `migraties/1007-klantdossier.sql:40`; `server.mjs:2328`, `notitie-dossier.mjs:226` |
| `cc.push.dossier` | De push na verwerking | `true` | `migraties/1007-klantdossier.sql:41`; `notitie-dossier.mjs:240` |
| `notitie.autotodo` | Een stap met een oppakker meteen op Ja | `true` | `migraties/1053-dossier-oppakker.sql:8`; `notitie-dossier.mjs:164` |
| `notitie.mailvoorstel` | Mails uit een notitie als voorstel in Concepten | `false` | `migraties/1051-notitie-mailvoorstel.sql:4`; `notitie-dossier.mjs:192` |
| `todo.postgres` (module Mail naar werk) | Kleine to-do's in PostgreSQL of in Notion | niet nagezocht | `mail/todo-db.mjs:20`; `server.mjs:1720-1721` |
| `mcp.notities` (module Uren-MCP) | De notitietools in de team-MCP | `false` volgens [inventaris/vlaggen.md](../../../inventaris/vlaggen.md), regel 89 | `urenmcp/mcp.mjs:70` |
| instelling `notitietodo` | Beleid van de AI-check voor todo's met deadline: `uit`, `schaduw`, `aan`; ontbreekt hij, dan `schaduw` | `{"stand": "schaduw"}` | `migraties/1004-notitie-dynamisch.sql:48`; `notitie-ai.mjs:68` |
| instelling `notion_notities` | De Notion-pagina voor algemene notities | geen rij | `notion-notities.mjs:61`, `notion-notities.mjs:131` |
| geheim `notion-schrijven`, anders `notion-cc` | Sleutel voor de Notion-kopie (waarde niet overgenomen) | — | `notion-notities.mjs:18-21` |
| geheim `notion-cc` | Sleutel voor Kleine to-do's in Notion (waarde niet overgenomen) | — | `server.mjs:1719` |

Vaste grenzen in de code:

| Grens | Waarde | Vindplaats |
|---|---|---|
| Titel | 1 tot 200 tekens | `notities.mjs:51`, `migraties/020-notities.sql:9` |
| Tekst | hooguit 100.000 tekens | `notities.mjs:52`, `migraties/020-notities.sql:10` |
| Aanvullen | hooguit 20.000 tekens | `notities.mjs:306` |
| Lijst | hooguit 300; begin 240 tekens | `notities.mjs:100`, `notities.mjs:104` |
| Versies in het antwoord | 50 | `notities.mjs:112` |
| Voorbereiden | 30 notities, begin 400 tekens | `notities.mjs:259-260` |
| Klantdossier | 500 regels | `notities.mjs:192` |
| Vraag; antwoord | 3 tot 500 tekens; hooguit 5000 tekens | `notities.mjs:134`, `notities.mjs:137` |
| Dossierregel; wie; antwoord | 3 tot 500 tekens; 120 tekens; 1000 tekens | `notities.mjs:207-208`, `notities.mjs:241` |
| Foto | 5 MB beeld; antwoord hooguit 20.000 tekens | `notities.mjs:23`, `notities.mjs:27` |
| Rust na de laatste wijziging | 2 minuten (`RUST_MS`) | `notitie-dossier.mjs:36`, `notitie-ai.mjs:17` |
| Notities per ronde | 3 | `notitie-dossier.mjs:225`, `notitie-ai.mjs:87` |
| Minimale tekst voor een ronde | 40 tekens | `notitie-dossier.mjs:231`, `notitie-ai.mjs:92` |
| Regels per soort; mails per notitie | 10; 5 | `notitie-dossier.mjs:39`, `notitie-dossier.mjs:97` |
| Bestaande regels naar het model | 200 gelezen, 80 in de prompt | `notitie-dossier.mjs:152`, `notitie-dossier.mjs:56` |
| Mailvoorstellen per dag; todo's zonder Ja per dag; AI-todo's per dag | 10; 10; 10 | `notitie-dossier.mjs:37-38`, `notitie-ai.mjs:18` |
| Mailgeschiedenis voor een adres | 3 jaar, 20 rijen | `notitie-dossier.mjs:112-113` |
| Deadline | vandaag tot 366 dagen later | `notitie-dossier.mjs:89-90` |
| `dossierNaarNotion` | 30 per soort per ronde | `notitie-dossier.mjs:284`, `notitie-dossier.mjs:306`, `notitie-dossier.mjs:320` |
| Notion-kopie | 50 per ronde, 350 ms tussen verzoeken, 4 pogingen, 30 s per verzoek, stukken van 2000 tekens | `notion-notities.mjs:57`, `notion-notities.mjs:40-41`, `notion-notities.mjs:33` |
| Model van de dossierronde | wachttijd 4 minuten | `server.mjs:2329` |
| Bewaren op het scherm | 1500 ms na de laatste toets | `app.js:2211`, `portaal/portaal.js:2281` |
| Foto op het toestel | hooguit 2000 px, JPEG 0,85, wachten 150 s | `app.js:2256-2259` |

Wat de module op het toestel bewaart: zie [offline en toestellen](offline-en-toestellen.md).
