# Assistent en gesprek: herkomst

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Datums staan in de bron vaak zonder jaar ("23 okt"); het jaar 2026 volgt uit de kop van hetzelfde bestand of dezelfde sectie. De plannen in `plannen/` waar de code naar verwijst staan buiten de repo en zijn niet gelezen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 23 oktober 2026 | Dennie | gezegd | *"Gewoon vaste templates. Maar wel dynamische templates."* Claude kiest alleen een vast bouwblok; de app vult het met echte gegevens | `scherm/kern.mjs:2-4`; langer citaat in `app.js:3916-3917` |
| 23 oktober 2026 | Dennie | waarneming | Hij opende Open en belandde zonder vragen op Je dag; daarom navigeert een herhaalde opdracht niet maar toont alleen een pil | `scherm/routes.mjs:42-43`, `app.js:3923-3924` |
| 23 oktober 2026 | `[onbekend]` | besluit | Het gesprek als motor, Command als scherm: het scherm-kanaal, `GET /api/project`, de gespreksnotities, de gesprekstools en de koppeling op afstand met het agent-account | `CLAUDE.md` sectie "Het scherm en de DZT-koppeling (23 okt 2026)" (`CLAUDE.md:1705-1717`), `migraties/951-scherm.sql:1-2`, `mcp-http.mjs:2` |
| 25 oktober 2026 | `[onbekend]` | besluit | De assistent-API voor DZT OS in demomodus, met een eigen prefix en eigen JWT-keuring; geen tabel | `assistent/api.mjs:2-7`, `docs/dzt-os-api-status.md:3-6` |
| 25 oktober 2026 | Dennie (akkoord gevraagd) | regel | De briefing gebouwd op een eigen branch; live pas op zijn akkoord volgens de documentatie | `docs/dzt-os-api-status.md:7`, `docs/dzt-os-api-status.md:252` |
| 25 oktober 2026 | `[onbekend]` | regel | De groeitools en het blok `groei` alleen in de lokale koppeling, nooit op afstand | `mcp.mjs:9`, `mcp-tools.mjs:47`, `server.mjs:389` |
| 26 oktober 2026 | `[onbekend]` | regel | Financiën en Leren alleen lokaal; het blok `learning` zonder reflectie-antwoorden | `mcp.mjs:10`, `mcp-tools.mjs:49`, `scherm/kern.mjs:31-36` |
| 27 oktober 2026 | `[onbekend]` | regel | De agenda in de briefing alleen voor de eigenaar, ook privé, zonder het privéfilter van Chief; `GET /agenda` erbij | `assistent/briefing.mjs:4-5`, `server.mjs:1666-1667` |
| 29 en 30 oktober 2026 | `[onbekend]` | besluit | `GET /api/project` met de inkoop per project (29 oktober) en de fase en blokkades per project (30 oktober) | `scherm/routes.mjs:10-13`, `scherm/routes.mjs:136-138` |
| 29 oktober 2026 | `[onbekend]` (het akkoord: Dennie) | regel | Het beleid `vraag_team` van de oudere Vraag DZT begint in de schaduw; `aan` pas na het Ja van Dennie. Het beheerscript (ASS-49) noemt dit; de code controleert het niet | `scripts/vraag.mjs:1-2`, `migraties/1016-vraag.sql:1-3`, `migraties/1016-vraag.sql:21` |
| 30 oktober 2026 | Dennie | besluit | Het tekstbestand `kantoor/dzt-voor-het-team.md` gaat mee in de oudere Vraag DZT: volgens de toets zei Dennie Ja; de eerste regel is `goedgekeurd: ja` (ASS-50) | `kantoor/toets-vraag.mjs:13`, `kantoor/dzt-voor-het-team.md:1-3`, `kantoor/vraag.mjs:9-10` |
| 30 oktober 2026 | `[onbekend]` | regel | Voorstellen van concepten zijn ook zonder Gmail te lezen; alleen de eigenaar zet ze in Gmail | `mcp-tools.mjs:129`, `mcp-tools.mjs:178` |
| 11 november 2026 | `[onbekend]` | regel | Een offerte alleen op akkoord via de koppeling, op het woord van de eigenaar | `mcp-tools.mjs:11-12` |
| 12 november 2026 | `[onbekend]` | regel | Een rapport als bijlage bij `concept_maken` alleen lokaal; het agent-account leest geen rapporten | `mcp-tools.mjs:67-68` |
| 18 november 2026 | `[onbekend]` | waarneming | Todo's en klanten staan sinds deze datum in DZT, niet meer in Notion | `mcp-tools.mjs:193`, `mcp-tools.mjs:218`, `mcp-tools.mjs:277` |
| 19 november 2026 | Dennie | gezegd | *"kan jij ook"*: Claude mag ontbrekende velden van een offerte-import meegeven, alleen uit de PDF of uit wat hij zegt | `mcp.mjs:200` |
| 20 november 2026 | `[onbekend]` | besluit | De webofferte via de koppeling; de body van de koppeling op afstand naar 15 MB | `mcp-tools.mjs:393`, `mcp-http.mjs:47` |
| 29 november 2026 | Dennie | gezegd | *"Via claude te bewerken maar ook zelf toe te voegen. HR module is alleen voor mij."* De HR-tools alleen lokaal | `mcp-tools.mjs:642-644` |
| 3 december 2026 | Dennie | besluit | *"Ja, volgens advies"* op fase 0 en 1 van Vraag DZT: eerst regel, dan de eigen index, dan pas AI | `vraagdzt/vraag.mjs:2`, `migraties/1344-vraagdzt.sql:1-2`, `CLAUDE.md:1939-1940` |
| 3 december 2026 | Dennie | gezegd | Vraag DZT in het zoekvenster: *"dat de zoekfunctie nog meer van een chatbot heeft als het systeem het niet kan vinden"* | `dzt-schil.js:1133`, `CLAUDE.md:1940-1941` |
| 3 december 2026 | Dennie | gezegd | *"Dennie kan hem lezen, dat staat erbij"*: de eigenaar leest de vragen; het venster zegt dat | `vraagdzt/vraag.mjs:160-161`, `dzt-schil.js:1192` |
| 3 december 2026 | `[onbekend]` | regel | Mailtools (zoeken, lezen, koppelen) voor de koppeling, alleen zakelijk gewogen gesprekken | `mcp-tools.mjs:281-282`, `server.mjs:383` |
| 3 december 2026 | `[onbekend]` | regel | `hr_schrijven` weigert een IBAN of BSN, ook als de beschrijving het al verbiedt | `mcp-tools.mjs:646-647` |
| 14 december 2026 | Dennie | gezegd | *"database stijl"*: korte antwoorden zonder lege velden (`doeKort`) | `mcp-tools.mjs:43` |
| 14 december 2026 | Dennie | besluit | *"Ja, volgens advies"* en *"Ja, bouw de chat-MCP"*: de chattools, alleen lezen en alleen lokaal | `mcp-tools.mjs:612-615` |
| 18 december 2026 | Dennie | besluit | *"1"* (keuze K4 B): orders, PO en offerte-akkoord niet meer op afstand, alleen lokaal | `server.mjs:386-387`, `mcp-tools.mjs:57`, `mcp-tools.mjs:337-338` |
| 19 december 2026 | Dennie | besluit | *"Bouw alles volgens advies"* (keuze 15): naast de eigenaar mag ook de techlead regels van Vraag DZT aanzetten; de schakelaar `vraagdzt` blijft een commando op de pc | `vraagdzt/vraag.mjs:58-60`, `CLAUDE.md:3897-3898` |
