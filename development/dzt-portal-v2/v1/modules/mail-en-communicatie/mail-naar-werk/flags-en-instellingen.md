# Mail naar werk: flags en instellingen

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Twee soorten schakelaars: flags in `feature_flag` en standen (`uit`, `schaduw`, `aan`) in `mail_actie_beleid`. De stand in productie is `[onbekend]`.

| Sleutel | Waar | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|---|
| `mail.ronde` | `feature_flag` | De mailronde schrijft taken | false | `migraties/1405-mail-ronde.sql:16`, `mail/mailronde.mjs:31` |
| `mail.ronde.schaduw` | `feature_flag` | De mailronde legt alleen vast | true | `migraties/1405-mail-ronde.sql:17`, `mail/mailronde.mjs:31` |
| `todo.postgres` | `feature_flag` | Kleine to-do's uit de tabel `todo` in plaats van Notion | false | `migraties/1210-todo.sql:19-21`, `mail/todo-db.mjs:21` |
| `koppelregel` | `mail_actie_beleid` | Koppelregel: vastleggen of ook koppelen | `schaduw` | `migraties/1345-mail-koppelregel.sql:22`, `mail/koppelregel.mjs:116` |
| `projectlog` | `mail_actie_beleid` | Mailregel in het projectlog | `schaduw` | `migraties/1358-mail-projectlog.sql:33`, `mail/projectlog-regel.mjs:19` |
| `projectbijlage` | `mail_actie_beleid` | Bijlagen naar Drive en Documenten | `schaduw` | `migraties/1359-project-alias-doc-geinstalleerd.sql:28`, `mail/projectbijlage.mjs:26` |
| `planblok` | `mail_actie_beleid` | Werkblokken door de ronde | `schaduw` | `migraties/600-mail-planblok-beleid.sql:4`, `mail/planblok.mjs:311` |
| `offertewijziging` | `mail_actie_beleid` | De actie offertewijziging | `schaduw` | `migraties/606-offertewijziging.sql:11`, `mail/offertewijziging.mjs:61` |
| De sleutel van elke mailactie | `mail_actie_beleid` | Alleen met `aan` voert `voerActiesUit` de actie uit | per sleutel (andere module) | `mail/notion-todo.mjs:198-199` |
| `werk.schrijver` | `feature_flag` | Teamticket in DZT Service in plaats van Linear | false | `migraties/1091-werk-schrijver.sql:6`, `mail/notion-todo.mjs:274` |
| `mail.gmail` | `feature_flag` | Gmail-koppeling bij het label | false | `migraties/105-mail-v1.sql:52`, `mail/notion-todo.mjs:261`, `mail/notion-todo.mjs:390` |
| `crm.postgres` | `feature_flag` via `crmAan` | Zonder deze geen koppelregelronde | false | `migraties/1216-crm.sql:21`, `klanten/crm-db.mjs:21`, `mail/koppelregel.mjs:132-133` |

Inschakelen gebeurt niet in de app: de rol van de app mag `mail_actie_beleid` niet wijzigen volgens de toets (`mail/toets.mjs:1156`); de migratie van `planblok` noemt `npm run mail -- acties planblok aan` (`migraties/600-mail-planblok-beleid.sql:2`). De flags van de mailronde zet `node mail/mailronde.mjs` (MLN-07).

Vaste grenzen in de code:

| Grens | Waarde | Vindplaats |
|---|---|---|
| Mailronde: uren, taken, gesprekken, per aanroep | 8 en 13; 15; 30; 6 | `mail/mailronde.mjs:23` |
| Mailronde: intern project zonder koppeling | 82 | `mail/mailronde.mjs:23` |
| Mailronde: labels | sales, inkoop, support, admin, tender en twee andere vaste labels | `mail/mailronde.mjs:24` |
| Mailronde: venster | sinds de vorige ronde, hooguit drie dagen; de eerste keer één dag | `mail/mailronde.mjs:192` |
| Mailronde: berichten per gesprek, tekens per bericht | 4; 1500 | `mail/mailronde.mjs:150-152` |
| Mailronde: model en time-out | `sonnet`, vijf minuten | `mail/mailronde.mjs:179` |
| Mailronde: deadline | tot 366 dagen vooruit | `mail/mailronde.mjs:92` |
| Uit mail: afgerond zichtbaar, aantal taken, rondes | zeven dagen; 200; 5 | `mail/mailronde.mjs:247-249` |
| Koppelregel: gesprekken per ronde, terugkijken, kandidaten | 300; 60 dagen; 6 | `mail/koppelregel.mjs:11`, `mail/koppelregel.mjs:115`, `mail/koppelregel.mjs:128` |
| Koppelregel: projectcode, woord in de naam | vier tekens; vijf tekens | `mail/koppelregel.mjs:21`, `mail/koppelregel.mjs:101` |
| Projectlog: berichten per ronde, voor het koppelen | 200; 14 dagen | `mail/projectlog-regel.mjs:18`, `mail/projectlog-regel.mjs:32` |
| Werk project bij: per dag, berichten, tekens, model | 20; 6; 4000; `sonnet` 120 seconden | `mail/projectvoorstel.mjs:10-12`, `mail/projectvoorstel.mjs:47` |
| Bijlage: soorten, grootte, per ronde, voor het koppelen | pdf, dwg, dxf, xlsx, xls, docx, doc, zip; 25 MB; 5; 14 dagen | `mail/projectbijlage.mjs:9-10`, `mail/projectbijlage.mjs:25`, `mail/projectbijlage.mjs:35` |
| Werkblok: per dag, marge, werkdag, dagen vooruit, aanname, leren | 2; 15 min; 09:00-17:30; 7; 30 min; vanaf 5 | `mail/planblok.mjs:33` |
| Werkblok: duur op zijn klik | 15, 30, 60, 120 of 240 min; vrije tijd 15 tot 240 min | `mail/planblok.mjs:441`, `mail/planblok.mjs:502` |
| Werkblok: pogingen, kandidaten, herkansingen | 5; 50; 20 | `mail/planblok.mjs:53`, `mail/planblok.mjs:219`, `mail/planblok.mjs:342` |
| Werkblok: route-geheugen, mislukte route | 500 regels; drie uur | `mail/planblok.mjs:249-253` |
| Uitvoerder: acties per tik, pogingen | 3; 5 | `mail/notion-todo.mjs:35` |
| Notion-client: versie, time-out, pogingen bij 429 | `2025-09-03`; 30 s; 3, wachten hooguit 10 s | `mail/notion-todo.mjs:35`, `mail/notion-todo.mjs:53-56` |
| Offertewijziging: vragen, model | 8 vragen van 10 tot 300 tekens; `sonnet` drie minuten | `mail/offertewijziging.mjs:96`, `mail/offertewijziging.mjs:182` |

Geheimen (alleen de naam van de plek): `notion-cc` (`server.mjs:1719`, `mail/todo-db.mjs:148`); `linear-lezen` (`server.mjs:1716`). Vaste ids in de code: de Notion-bron van Kleine to-do's (`mail/notion-todo.mjs:34`).

Op het toestel bewaart deze module niets.
