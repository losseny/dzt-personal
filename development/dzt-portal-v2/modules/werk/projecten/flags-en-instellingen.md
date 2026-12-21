# Projecten: flags en instellingen

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `werk` | Alle routes van Projecten, het projectlog, de notities, Vraag update en de overdracht; uit = 404 | false | `migraties/1020-werk.sql:135`; `werk/spiegel.mjs:19`; `werk/projecten.mjs:175` |
| `werk.schrijver` | Vraag update, het antwoord en de overdracht (maken en uitvoeren) bestaan pas als die aan staat; de import uit Linear is dan dicht | false | `migraties/1091-werk-schrijver.sql:6`; `werk/spiegel.mjs:22`; `werk/routes.mjs:121-125`; `werk/overleg.mjs:90`; `werk/projecttaken.mjs:59` |
| `werk.overdracht` | De ronde van de overdracht; uit = de ronde doet niets, plan en voorvertoning werken | true | `migraties/1168-service-los.sql:69`; `werk/overleg.mjs:18`, `werk/overleg.mjs:90` |
| `projecttaken.notion` | De uitwisseling van projecttaken met Notion | false | `migraties/1055-projecttaken-notion.sql:43`; `werk/projecttaken.mjs:29`; `server.mjs:2068` |
| `klantportaal` | Klantaccounts op de projectpagina en "Ook voor de klant" bij een opmerking | false | `migraties/1189-klantportaal.sql:72`; `werk/projecten.mjs:432`, `werk/projecten.mjs:1003` |
| `learning`, `learning.kennis` | Handleidingen bij een taak | false, true | `migraties/961-learning.sql:189`; [inventaris/vlaggen.md](../../../inventaris/vlaggen.md); `werk/projecten.mjs:955` |
| instelling `project_auto` | De regel uit de agenda: `uit`, `schaduw` of `aan`; een onbekende waarde telt als `uit` | `{"stand": "schaduw"}` | `migraties/1331-project-auto.sql:27`; `werk/projectauto.mjs:19`, `werk/projectauto.mjs:222-225` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Projecten op het bord | 200, nieuwste eerst | `werk/projecten.mjs:297` |
| Taken op deadline | 60 | `werk/projecten.mjs:313` |
| Fases per project | 99 | `werk/projecten.mjs:608` |
| Stappen per fase uit een soort of template | 200 (`STAPPEN_PER_FASE`) | `werk/projecten.mjs:110` |
| Fases uit een template | 20 | `werk/projecten.mjs:712` |
| Taaknummer per fase | 999 | `werk/projecten.mjs:822` |
| Wacht op taken | 20 | `werk/projecten.mjs:909` |
| Tags per taak | 8, elk hooguit 30 tekens | `werk/projecten.mjs:875`, `migraties/1164-projectstap-nummer-wacht-tags.sql:6` |
| Alias per project | 10, elk 3 tot 40 tekens | `werk/projecten.mjs:521` |
| Vul aan met AI | 3 per project per dag; 12 taken, 3 per fase, 20 bestelregels, 8 vragen; 90 s | `werk/aanvulling.mjs:15-16`, `werk/projecten.mjs:258` |
| Templates bewaren | 10 per 24 uur (hele team) | `werk/projecten.mjs:692` |
| Projectlog lezen | 200 (route), 60 (projectpagina) | `werk/projectlog.mjs:33`, `werk/projecten.mjs:404` |
| Projectnotitie | 4000 tekens; 50 per persoon per dag; 20 voorstellen; model 3 minuten; opnieuw na 10 minuten bezig | `werk/projectnotitie.mjs:140-142`, `werk/projectnotitie.mjs:18`, `server.mjs:2301`, `werk/projectnotitie.mjs:236` |
| Meeting | 20000 tekens per stuk; 100.000 per meeting; lijst 50 | `werk/projectnotitie.mjs:189`, `werk/projectnotitie.mjs:111`, `werk/projectnotitie.mjs:178` |
| Notion-ronde | 40 taken per ronde; terug om de vijf rondes; wachten tot 60 minuten na een fout | `werk/projecttaken.mjs:170`, `server.mjs:2078`, `werk/projecttaken.mjs:153` |
| Agenda vooruit | 120 dagen (`DAGEN_VOORUIT`) | `werk/projectauto.mjs:20` |
| Projecten die aandacht vragen | 5 (`HOME_MAX`) | `werk/projectauto.mjs:20` |
| Standregel | rood binnen 7 dagen onder 80%; oranje binnen 14 dagen onder 50%; geen uitvoerder binnen 30 dagen | `werk/projectauto.mjs:190-193` |
| Overdracht | 1 tot 10 ontvangers; lijst 10 overdrachten | `werk/overleg.mjs:146`, `werk/overleg.mjs:227` |
| Vraag update | vraag 300, antwoord 4000 tekens | `werk/overleg.mjs:161`, `werk/overleg.mjs:208` |

## Wat het scherm op het toestel bewaart

| Sleutel | Wat | Vindplaats |
|---|---|---|
| `werk.bordKlein` (`localStorage`) | Uitzoomen op het bord | `werk/scherm.js:1981` |
| `dzt-bespreek-waar-<project>` (`localStorage`) | De plek van de meeting in Bespreken met klant | `werk/scherm.js:3486-3487` |
