# Feature flags

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Uit de migraties: de rijen van `INSERT INTO feature_flag` (sleutel en beginwaarde). Uit de code: `vlag(db, 'sleutel')` en constanten met `VLAG` in de naam. De beginwaarde is die van de eerste migratie; de stand in productie staat in de database en is hier `[onbekend]`.

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Aantal sleutels: **138** (138 uit migraties, 111 uit code).

| Sleutel | Begin (migratie) | Migratie | Modules in code |
|---|---|---|---|
| `beveiliging.bot` | true | `1435-securitybot.sql` | beveiliging |
| `beveiliging.bot.schaduw` | true | `1435-securitybot.sql` | beveiliging |
| `beveiliging.mail` | true | `1445-securitybot-melding.sql` | niet gevonden in code |
| `beveiliging.teammail` | false | `1485-securitybot-teammail.sql` | niet gevonden in code |
| `beveiliging.voorstel` | true | `1460-securitybot-voorstel-uit.sql` | niet gevonden in code |
| `board.tips` | false | `616-board-tips.sql` | kantoor |
| `care.mail` | false | `1310-care-maand-en-mail.sql` | care |
| `care.mail.auto` | false | `1311-care-mail-auto.sql` | care |
| `care.rapport` | true | `1221-care-rapport.sql` | care |
| `care.reis` | false | `1134-care-reis.sql` | care |
| `care.reis.schaduw` | true | `1134-care-reis.sql` | care |
| `cc.financien` | true | `941-financien.sql` | financien |
| `cc.fit` | false | `502-fit.sql` | fit, scripts |
| `cc.groei` | false | `605-groei.sql` | groei |
| `cc.opvolgen` | false | `504-opvolgen.sql` | kantoor, opvolgen |
| `cc.push.dagbriefing` | false | `501-meldingen.sql` | niet gevonden in code |
| `cc.push.dossier` | true | `1007-klantdossier.sql` | (root) |
| `cc.push.fit-avond` | false | `503-fit-coach.sql` | niet gevonden in code |
| `cc.push.fit-ochtend` | false | `503-fit-coach.sql` | niet gevonden in code |
| `cc.push.opvolging` | false | `510-offertedossier.sql` | kantoor |
| `cc.push.stil` | true | `130-mail-stil.sql` | mail |
| `cc.push.vertrek` | false | `513-push-vertrek.sql` | niet gevonden in code |
| `cc.push.vertrek-meten` | true | `513-push-vertrek.sql` | niet gevonden in code |
| `cc.push.vraag` | false | `117-push-vraag.sql` | (root), mail |
| `cc.triage` | false | `505-triage.sql` | (root), triage |
| `cc.triage.live` | false | `505-triage.sql` | triage |
| `cc.verbouwing` | false | `602-verbouwing.sql` | verbouwing |
| `chat.koppeling` | false | `1436-chat-koppelbaar.sql` | chat |
| `codex.publicatie` | false | `1506-codex-publicatie.sql` | codex |
| `content` | true | `1141-content.sql` | content |
| `crm.klanttabel` | false | `1283-klantprofiel-en-contacten.sql` | klanten |
| `crm.postgres` | false | `1216-crm.sql` | klanten |
| `dag.denktank` | true | `901-denktank.sql` | dag |
| `groei.leren` | false | `607-groei-leren.sql` | groei |
| `groei.rapport` | false | `1010-groei-rapport.sql` | groei |
| `kantoor.afgehandeld` | false | `508-kantoor-afgehandeld.sql` | kantoor |
| `kantoor.meldingen` | false | `201-kantoor.sql` | kantoor |
| `kantoor.motor` | false | `201-kantoor.sql` | kantoor |
| `kantoor.offerte` | false | `507-kantoor-offerte.sql` | kantoor |
| `kantoor.push.offerte` | false | `507-kantoor-offerte.sql` | kantoor |
| `ketens.beantwoord` | false | `303-mail-sync.sql` | (root) |
| `ketens.postgres` | false | `1217-ketens-postgres.sql` | (root), ketens |
| `ketens.volgende` | false | `304-keten-vanzelf.sql` | (root) |
| `ketens.wacht` | false | `304-keten-vanzelf.sql` | (root) |
| `klant.signaal` | false | `1395-nieuwe-klant-signaal.sql` | klanten |
| `klant.signaal.schaduw` | true | `1395-nieuwe-klant-signaal.sql` | klanten |
| `klantlogin.mail` | false | `1240-klantlogin-mail.sql` | klantportaal |
| `klantportaal` | false | `1189-klantportaal.sql` | klantportaal, webofferte, werk |
| `learning` | false | `961-learning.sql` | learning, werk, zoek |
| `learning.kennis` | true | `1008-kennisbank.sql` | learning, vraagdzt |
| `learning.kennis.bijlagen` | false | `1415-kennis-bijlagen.sql` | learning |
| `learning.kennis.export` | false | `1415-kennis-bijlagen.sql` | learning |
| `learning.push` | false | `997-learning-push.sql` | learning |
| `learning.push.schaduw` | true | `997-learning-push.sql` | learning |
| `licentie.mail` | true | `1495-licentie-mail.sql` | niet gevonden in code |
| `mail.afzender` | true | `1577-mail-zuinig.sql` | mail |
| `mail.afzender.live` | false | `1577-mail-zuinig.sql` | mail |
| `mail.archief` | false | `115-mail-archiveren.sql` | mail |
| `mail.concepten` | false | `114-mail-ai-concepten.sql` | mail |
| `mail.concepten.schaduw` | false | `135-mail-concepten-stapel.sql` | mail |
| `mail.filter` | false | `1360-mail-filter.sql` | mail |
| `mail.gelezen` | false | `1354-mail-gelezen.sql` | mail |
| `mail.gmail` | false | `105-mail-v1.sql` | (root), inkoop, mail, scripts |
| `mail.klaar_todo` | false | `303-mail-sync.sql` | (root) |
| `mail.linear` | false | `107-mail-werk-en-uren.sql` | mail |
| `mail.ronde` | false | `1405-mail-ronde.sql` | mail |
| `mail.ronde.schaduw` | true | `1405-mail-ronde.sql` | mail |
| `mail.samenvatting` | false | `1361-mail-samenvatting.sql` | mail |
| `mail.samenvatting.kort` | true | `1577-mail-zuinig.sql` | mail |
| `mail.weging` | false | `113-mail-weging.sql` | (root), mail |
| `mail.weging.live` | false | `113-mail-weging.sql` | mail |
| `mail.werklijst` | false | `122-mail-werkitem.sql` | mail |
| `marketing` | false | `1160-marketing.sql` | marketing |
| `mcp.factuur` | false | `1505-mcp-factuur.sql` | niet gevonden in code |
| `mcp.kennis` | false | `1112-mcp-groepen.sql` | niet gevonden in code |
| `mcp.klanten` | false | `1342-mcp-groepen-team.sql` | niet gevonden in code |
| `mcp.notities` | false | `1342-mcp-groepen-team.sql` | niet gevonden in code |
| `mcp.offerte` | false | `1112-mcp-groepen.sql` | niet gevonden in code |
| `mcp.portaal` | false | `1342-mcp-groepen-team.sql` | niet gevonden in code |
| `mcp.stijl` | false | `1340-mcp-stijl.sql` | niet gevonden in code |
| `mcp.werk` | false | `1112-mcp-groepen.sql` | niet gevonden in code |
| `mcp.zoeken` | false | `1342-mcp-groepen-team.sql` | niet gevonden in code |
| `neryx.doc` | false | `1425-neryx-documentatie.sql` | neryx, werk |
| `neryx.doc.schrijven` | false | `1425-neryx-documentatie.sql` | neryx |
| `notitie.autotodo` | true | `1053-dossier-oppakker.sql` | (root) |
| `notitie.dossier` | true | `1007-klantdossier.sql` | (root) |
| `notitie.mailvoorstel` | false | `1051-notitie-mailvoorstel.sql` | (root) |
| `offertelink.mail` | false | `1322-offerte-link-code.sql` | webofferte |
| `oplevering.akkoord.mail` | false | `1290-oplevering-akkoord.sql` | oplevering |
| `payroll.gmail.auto` | true | `1541-payroll-gmail.sql` | niet gevonden in code |
| `portaal.offline` | false | `1194-portaal-offline.sql` | (root) |
| `portaal.offline.team` | false | `1194-portaal-offline.sql` | (root) |
| `projectdoc.punten` | false | `1420-projectdoc-punten.sql` | werk |
| `projecttaken.notion` | false | `1055-projecttaken-notion.sql` | werk |
| `regels` | true | `1042-regels.sql` | regels |
| `sales.eigen_pipeline` | false | `006-koppelingen-en-flags.sql` | (root), salesdb |
| `salesapp` | false | `1030-salesapp.sql` | salesapp |
| `scherm.delen` | false | `1346-scherm-delen.sql` | chat |
| `seizoen.push` | false | `1087-seizoen-push.sql` | seizoen |
| `seizoen.push.schaduw` | true | `1087-seizoen-push.sql` | seizoen |
| `support.escalatie` | false | `1390-support-escalatie.sql` | werk |
| `support.escalatie.mail` | true | `1431-escalatie-mail.sql` | niet gevonden in code |
| `support.escalatie.schaduw` | true | `1390-support-escalatie.sql` | werk |
| `teambord` | false | `1380-teambord-modus.sql` | teambord |
| `teambord.team` | false | `1380-teambord-modus.sql` | teambord |
| `todo.postgres` | false | `1210-todo.sql` | locatie, mail |
| `uren.automatisch` | false | `029-uren-assistent.sql` | (root) |
| `uren.herinnering` | false | `998-uren-herinnering.sql` | urenapp |
| `uren.herinnering.schaduw` | true | `998-uren-herinnering.sql` | urenapp |
| `uren.mcp` | false | `1111-uren-mcp.sql` | urenmcp |
| `uren.offline` | false | `1188-uren-offline.sql` | urenapp |
| `uren.offline.team` | false | `1188-uren-offline.sql` | urenapp |
| `uren.reisrij` | false | `1185-reisrij.sql` | urenapp |
| `uren.reisrij.team` | false | `1185-reisrij.sql` | urenapp |
| `uren.reisvraag` | false | `1155-uren-reisvraag.sql` | (root) |
| `verlof` | true | `1550-verlof.sql` | verlof |
| `verlof.team` | false | `1550-verlof.sql` | verlof |
| `verslag` | true | `1056-verslag.sql` | verslag |
| `voortgang` | true | `1316-voortgang.sql` | klantportaal, voortgang |
| `werk` | false | `1020-werk.sql` | klantportaal, werk |
| `werk.antwoord` | false | `1128-werk-antwoord.sql` | niet gevonden in code |
| `werk.brug` | true | `1510-werk-brug.sql` | werk |
| `werk.intake` | false | `1127-werk-intake.sql` | werk |
| `werk.intake.heropen` | false | `1186-overdracht-leider-heropen.sql` | niet gevonden in code |
| `werk.intake.schaduw` | true | `1127-werk-intake.sql` | niet gevonden in code |
| `werk.overdracht` | true | `1168-service-los.sql` | werk |
| `werk.push` | false | `1121-werk-push.sql` | werk |
| `werk.push.schaduw` | true | `1121-werk-push.sql` | werk |
| `werk.schrijver` | false | `1091-werk-schrijver.sql` | werk |
| `werk.stagepool` | true | `1137-stagepool.sql` | niet gevonden in code |
| `werk.storing` | true | `1135-storingen.sql` | werk |
| `werk.storing.sluiten` | true | `1289-oplevering-zonder-handtekening.sql` | niet gevonden in code |
| `werk.storing.ticket` | true | `1135-storingen.sql` | niet gevonden in code |
| `werk.terugkerend` | false | `1122-werk-terugkerend.sql` | werk |
| `werk.terugkerend.schaduw` | true | `1122-werk-terugkerend.sql` | werk |
| `werknemers` | true | `1293-werknemers.sql` | niet gevonden in code |
| `werknemers.belletje` | false | `1293-werknemers.sql` | werknemers |
| `wispr` | true | `1050-wispr.sql` | wispr |

## Migraties die een flag later wijzigen of weghalen

- `511-bundels.sql`
- `512-bundels-nacht.sql`
- `1189-klantportaal.sql`
- `1209-kennis-in-postgres.sql`
- `1431-escalatie-mail.sql`
