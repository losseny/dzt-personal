# Service: flags en instellingen

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De beginwaarde komt uit de migratie die de flag maakt; een latere migratie die hem verandert, staat erbij. De stand in productie is `[onbekend]`. De inventaris noemt een deel van deze flags "niet gevonden in code" omdat de code ze via een constante leest (bijvoorbeeld `ANTWOORD`, `HEROPEN`, `POOL`, `STORING_TICKET`).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `werk` | Service bestaat (routes, spiegel) | false | `migraties/1020-werk.sql:135`; gelezen in `werk/routes.mjs:117`, `werk/spiegel.mjs:335` |
| `werk.schrijver` | Het portaal schrijft; Linear alleen-lezen | false; de overstap zet hem aan | `migraties/1091-werk-schrijver.sql:6`, `werk/spiegel.mjs:412` |
| `werk.intake` | Supportmail wordt echt ticket; de brug stopt | false | `migraties/1127-werk-intake.sql:42-45`, `werk/support.mjs:31`, `werk/spiegel.mjs:273` |
| `werk.intake.schaduw` | Met `werk.intake` uit alleen vastleggen | true | `migraties/1127-werk-intake.sql:42-45`, `werk/support.mjs:35` |
| `werk.intake.heropen` | Een klantmail heropent een ticket op Klaar | false | `migraties/1186-overdracht-leider-heropen.sql:8-10`, `werk/support.mjs:203` |
| `werk.antwoord` | Antwoord klaarzetten als Gmail-concept | false | `migraties/1128-werk-antwoord.sql:17-19`, `werk/support.mjs:275`, `werk/support.mjs:301` |
| `werk.brug` | De brug uit de Linear-intake | true | `migraties/1510-werk-brug.sql:4-6`, `werk/spiegel.mjs:275` |
| `werk.storing` | Monitoringmail wordt een melding bij het apparaat; de lijst Storingen | true | `migraties/1135-storingen.sql:38-41`, `werk/storing.mjs:25`, `werk/storing.mjs:286` |
| `werk.storing.ticket` | Ticket na 30 minuten | true | `migraties/1135-storingen.sql:38-41`, `werk/storing.mjs:233` |
| `werk.storing.sluiten` | Stil is dicht na 5 dagen | true | `migraties/1289-oplevering-zonder-handtekening.sql:11-13`, `werk/storing.mjs:267` |
| `werk.stagepool` | De stagepool | true | `migraties/1137-stagepool.sql:27-28`, `werk/stagepool.mjs:13`, `werk/stagepool.mjs:19` |
| `werk.push` | Push bij een ticket op je naam | false | `migraties/1121-werk-push.sql:16-19`, `werk/push.mjs:16` |
| `werk.push.schaduw` | Met `werk.push` uit alleen vastleggen | true | idem |
| `werk.terugkerend` | Terugkerende tickets maken | false | `migraties/1122-werk-terugkerend.sql:27-30`, `werk/terugkerend.mjs:16` |
| `werk.terugkerend.schaduw` | Met `werk.terugkerend` uit alleen teruggeven | true | idem |
| `support.escalatie` | Escalatie aan | false; `migraties/1431-escalatie-mail.sql:8` zet hem aan | `migraties/1390-support-escalatie.sql:44-47`, `werk/escalatie.mjs:27` |
| `support.escalatie.schaduw` | Met escalatie uit alleen vastleggen | true; `migraties/1431-escalatie-mail.sql:9` zet hem uit | idem |
| `support.escalatie.mail` | Mail bij trap 3 | true | `migraties/1431-escalatie-mail.sql:5-7` |
| `cc.triage` | De triagezeef leest | false | `migraties/505-triage.sql:14-16`, `triage/ronde.mjs:57` |
| `cc.triage.live` | De triagezeef zet echt dicht; uit = schaduw | false | idem, `triage/ronde.mjs:60` |
| `werk.overdracht` | De ronde van de overdracht voert uit; uit = de ronde doet niets, plannen en de voorvertoning blijven werken | true | `migraties/1168-service-los.sql:68-69`, `werk/overleg.mjs:18`, `werk/overleg.mjs:90` |

`cc.triage` en `cc.triage.live` worden gezet met `npm run triage -- aan | uit | live | schaduw` (`scripts/triage.mjs:12`, `scripts/triage.mjs:16`; zie SVC-60). De ronde van de overdracht vraagt ook `werk.schrijver` (`werk/overleg.mjs:90`). Vraag update, het antwoord en het maken en wijzigen van een overdracht bestaan pas als `werk.schrijver` aan staat; anders 404 (`werk/routes.mjs:121-125`, `werk/overleg.mjs:137`, `werk/overleg.mjs:159`, `werk/overleg.mjs:203`). Lezen (`GET /api/werkupdates`, `GET /api/werkupdate`, `GET /api/werkoverdracht`) vraagt alleen `werk` (`werk/overleg.mjs:182`, `werk/overleg.mjs:192`, `werk/overleg.mjs:226`). Tot 21 december 2026 stond dit bij de module Projecten.
| `klantportaal` (module Mijn DZT) | Bericht aan de klant; `mijn_dzt` in het detail | false | `werk/routes.mjs:393`, `werk/routes.mjs:604` |
| `learning`, `learning.kennis` (module Learning) | Kennissuggesties | false, true | `werk/support.mjs:291` |

## Instellingen

| Sleutel | Wat | Beginwaarde | Vindplaats |
|---|---|---|---|
| `instelling` `troubleshoot` | Stand van Troubleshoot: uit, eigenaar of team | `{"stand": "eigenaar"}` | `migraties/1336-troubleshoot.sql:24`, `werk/troubleshoot.mjs:145` |
| `config.support_mailbox` | Het adres van de supportmailbox (waarde niet overgenomen) | in `config.json` `[onbekend]` | `werk/support.mjs:3-4` (commentaar) |
| De eigenaar (`EIGENAAR`) | De e-mail van de eigenaar, voor klus, triage, Troubleshoot, de escalatie en privémail | uit de configuratie van de server `[onbekend]` | `server.mjs:1040`, `server.mjs:1047`, `server.mjs:1049`, `server.mjs:2148` |
| Geheim `linear-lezen` | De sleutel voor Linear (lezen; schrijven mag maar het slot weigert na de overstap); ook gelezen door de twee droogloopscripts | geheimenstore | `server.mjs:1716`, `scripts/intake-droogloop.mjs:16`, `scripts/triage.mjs:18` |
| Geheim `smtp-relay` | De relay voor de mail bij trap 3 | geheimenstore | `werk/escalatie.mjs:105` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Rijen in de ticketlijst | 200 | `werk/routes.mjs:280-284` |
| Items op het Dev-bord | 500 | `werk/routes.mjs:302` |
| Bulk | 1 tot 50 items | `werk/routes.mjs:484` |
| Labels per item; lengte van een label | 20; 60 tekens | `werk/routes.mjs:227`, `werk/routes.mjs:652` |
| Titel; omschrijving | 500; 100000 tekens | `werk/routes.mjs:625-626` |
| Opmerking; klantcontact; sluitopmerking | 20000; 10000; 20000 tekens | `werk/routes.mjs:599`, `werk/routes.mjs:582`, `werk/routes.mjs:556` |
| Volgende stap; beoogde oplossing; titel voor de klant | 500; 1000; 200 tekens | `werk/routes.mjs:185-186`, `werk/routes.mjs:209` |
| Foto's | 4 per opmerking, 3 MB, lange zijde 1800 px | `werk/foto.mjs:5-6`, `werk/scherm.js:1582` |
| Stagepool | klaar als 5 tot 1000 tekens; 15 tot 480 minuten; starter de eerste 28 dagen; melding na 30 dagen | `werk/routes.mjs:464-465`, `werk/stagepool.mjs:15`, `werk/stagepool.mjs:58` |
| Stil op een ticket | amber vanaf 7, rood vanaf 14 dagen | `werk/kern.mjs:362` |
| Stil in Wie doet wat; radar | 7 dagen; 3 dagen, hooguit 2 regels | `werk/signalen.mjs:8-10` |
| Leg uit met AI | 10 per ticket per dag; model 90 seconden | `werk/uitleg.mjs:9`, `werk/routes.mjs:114` |
| Troubleshoot | 30 per persoon per dag; vraag 4 tot 1000 tekens; antwoord 20 tot 6000; bezig hooguit 15 minuten; kennis 5 stukken | `werk/troubleshoot.mjs:29-31`, `werk/troubleshoot.mjs:65-66`, `werk/troubleshoot.mjs:166` |
| Kennissuggesties | 3 (hooguit 8); 12 zoekwoorden | `werk/support.mjs:377`, `werk/support.mjs:387`, `werk/support.mjs:398` |
| Intake | 100 berichten per ronde; omschrijving 8000, vervolgbericht 4000 tekens | `werk/support.mjs:192`, `werk/support.mjs:133`, `werk/support.mjs:225` |
| Overig op support | 7 dagen; 200 regels | `werk/support.mjs:110`, `werk/support.mjs:331-332` |
| De intake bekijken | 50 regels | `werk/support.mjs:362` |
| Antwoord | 1 tot 20000 tekens; één open concept | `werk/support.mjs:302`, `werk/support.mjs:308-312` |
| Storingen | ticket na 30 minuten; samenvoegen binnen 3 minuten; nieuwe reeks na 24 uur; dicht na 5 dagen; 20 herkomsten per melding; 20 tickets per ronde; lijst 7 dagen en 200 apparaten | `werk/storing.mjs:26-28`, `werk/storing.mjs:155`, `werk/storing.mjs:238`, `werk/storing.mjs:299` |
| Escalatie | trappen na 60, 120, 240 werkminuten (de helft bij Paraat of All-in); werkdag 08:00-18:00, Paraat en All-in 08:00-20:00; push hooguit één per uur per ticket; team = rooster van de laatste 8 weken; alleen tickets vanaf 14 december 2026 | `werk/escalatie.mjs:35`, `werk/escalatie.mjs:63`, `werk/escalatie.mjs:174`, `werk/escalatie.mjs:130`, `werk/escalatie.mjs:29` |
| Push | inboxregels van de laatste 12 uur; 50 per ronde | `werk/push.mjs:28`, `werk/push.mjs:31` |
| Linear | 25 issues per vraag met 50 opmerkingen; volle ronde na 24 uur; 5 minuten overlap; 80 pagina's per ronde (1000 bij de overstap); bijlagen 20 MB en 5 minuten per ronde | `werk/spiegel.mjs:37`, `werk/spiegel.mjs:348-350`, `werk/spiegel.mjs:334`, `werk/spiegel.mjs:402`, `werk/spiegel.mjs:125-126` |
| Triagezeef | 60 lezen, 24 dichtzetten per ronde; hartslag rood na 2 werkdagen | `triage/ronde.mjs:19`, `triage/triagezeef.mjs:128` |
| Nieuwe klus | notitie 400 tekens; omschrijving 1900 tekens | `klus/templates.mjs:85`, `klus/templates.mjs:21` |
| Vraag update | vraag hooguit 300 tekens; antwoord 1 tot 4000 tekens; lezen de laatste 3 verzoeken; één open verzoek per stuk werk | `werk/overleg.mjs:161`, `werk/overleg.mjs:208`, `werk/overleg.mjs:26`, `migraties/1168-service-los.sql:27` |
| Overdracht | 1 tot 10 ontvangers; hooguit 10 namen zonder account van hooguit 80 tekens; de laatste 10 overdrachten op het scherm; ronde elke 5 minuten; zwaar = prioriteit 1 of 2 of over de datum; een project dat de ontvanger leidt telt 100 | `werk/overleg.mjs:146`, `werk/overleg.mjs:150`, `werk/overleg.mjs:227`, `server.mjs:2155`, `werk/overleg.mjs:71`, `werk/overleg.mjs:75` |
| Droogloop van de intake | standaard 60 dagen; 100 issues per pagina, hooguit 30 pagina's; 30 seconden per vraag; onderwerp 120 tekens in de uitvoer | `scripts/intake-droogloop.mjs:15`, `scripts/intake-droogloop.mjs:17`, `scripts/intake-droogloop.mjs:31`, `scripts/intake-droogloop.mjs:22`, `scripts/intake-droogloop.mjs:64` |
| Droogloop van de triagezeef | 60 issues; 30 seconden | `scripts/triage.mjs:20-21` |

## Op het toestel

De Werk-schil bewaart de filters en keuzes alleen in het geheugen van de pagina (`werk/scherm.js:363`, `werk/scherm.js:454-457`, `werk/scherm.js:3227`, `werk/scherm.js:3232-3233`). Offline en de opslag op het toestel horen bij de module werk-scherm.
