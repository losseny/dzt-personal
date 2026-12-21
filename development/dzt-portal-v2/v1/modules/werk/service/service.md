# Module: Service

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap.
Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Service is het ticketsysteem van DZT: tickets en dev-items in de tabel `werkitem`, met een werklog, uren, labels, een stagepool, storingen per apparaat uit de monitoringmail, de intake van de supportmailbox en een escalatie van tickets zonder eigenaar. Het scherm is de Werk-schil (`werk/scherm.js`) op `service.dztechnologies.dev`, op `projecten.dztechnologies.dev` en onder `/werk` op elk ander adres (`server.mjs:243-252`, `server.mjs:1220-1223`). Van het menu van die schil horen Mijn werk, Tickets, Dev, Wie doet wat, Zoeken, Cijfers en Beheer bij Service; Projecten, Klanten, Chat en Seizoen horen bij andere modules (`werk/scherm.js:4949`). Tot de overstap van 4 november 2026 was Linear de schrijver en las Service een spiegel van Linear; met de vlag `werk.schrijver` aan schrijft alleen het portaal (`werk/OVERSTAP.md:6-20`, `werk/spiegel.mjs:19-22`). Daaromheen staan regels zonder AI (storingen, ruis, escalatie, terugkerende tickets, push) en drie denk-taken op de klik van het team (Leg uit met AI, Troubleshoot en het concept voor een kennisartikel).

## Afbakening en bestanden

Erbij: de routes in `werk/routes.mjs`, `werk/support.mjs`, `werk/storing.mjs`, `werk/escalatie.mjs` en `werk/troubleshoot.mjs`; de rondes in `werk/spiegel.mjs`, `werk/support.mjs`, `werk/storing.mjs`, `werk/escalatie.mjs`, `werk/push.mjs`, `werk/stagepool.mjs` en `werk/terugkerend.mjs`; de lezers voor andere modules (`werk/lezers.mjs`, `werk/signalen.mjs`); de taaktemplates (`klus/`) en de triagezeef van Linear (`triage/`); sinds 21 december 2026 ook Vraag update en de overdracht van werk (`werk/overleg.mjs`), de droogloop van de intake (`scripts/intake-droogloop.mjs`), het beheerscript van de triagezeef (`scripts/triage.mjs`) en het beheerscript `scripts/werk.mjs`; van `werk/scherm.js` de schermen Mijn werk, Tickets, het ticketdetail, Zoeken, Wie doet wat, het Dev-bord, Cijfers en Beheer; van `app.js` de Linear-triage en het blok Nieuwe klus.

Niet erbij (zie [koppelingen](koppelingen.md)): projecten en projecttaken (module projecten); het raamwerk van de Werk-schil, offline en de servicewerker (module werk-scherm); de projectdocumentatie (module project-documenten); de klantkaart; Mijn DZT; de securitybot; Vraag DZT; het seizoen; de uren zelf; de Team-MCP; sinds 21 december 2026 ook het samenvoegen en de regel tegen dubbele projecten (`werk/dubbel.mjs`), de rol partner (`werk/partner.mjs`) en de toetsen `werk/toets-partner.mjs` en `werk/toets-klantoverzicht.mjs` (module projecten) en het manifest van de Werk-schil (`werk/werk.webmanifest`, module werk-scherm).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `werk/routes.mjs` | De routes van tickets en dev-items, `maakTicket`, `mijnWerk`, het schrijfpad `wijzig()` | 793 |
| `werk/kern.mjs` | Pure regels: statussen, Care en geen contract, de sluitregel, het Dev-bord, Stand van zaken, Mijn werk, terugkerende periodes, `TEAM`; ook regels van Projecten | 460 |
| `werk/spiegel.mjs` | De Linear-spiegel, de bijlagen, de brug, de overstap, het slot en de vergelijking | 491 |
| `werk/support.mjs` | Intake van de supportmailbox, ruis, heropenen, antwoordconcept, kennissuggesties | 400 |
| `werk/storing.mjs` | Storingen per apparaat, ticket na 30 minuten, stil is dicht | 318 |
| `werk/escalatie.mjs` | De klok, de trappen, het rooster, de ochtendbundel | 280 |
| `werk/escalatie-schakelaar.mjs` | Script om de escalatie aan, uit of in de schaduw te zetten | 17 |
| `werk/troubleshoot.mjs` | Troubleshoot bij een ticket en het concept voor een kennisartikel | 300 |
| `werk/uitleg.mjs` | Prompt en keuring van Leg uit met AI | 51 |
| `werk/aanvulling.mjs` | Maskeren van klantnamen (`verbodenVan`, `maskeer`); verder Vul aan met AI van Projecten | 158 |
| `werk/lezers.mjs` | Tickets lezen voor andere modules na de overstap; Wacht op jou | 156 |
| `werk/signalen.mjs` | Het open werk als signaal (stil, over de datum, radar) | 90 |
| `werk/stagepool.mjs` | De stagepool: oppakken en de melding na 30 dagen | 62 |
| `werk/terugkerend.mjs` | De ronde van terugkerende tickets | 50 |
| `werk/push.mjs` | Push bij een ticket op je naam | 58 |
| `werk/foto.mjs` | Foto's bij een opmerking | 36 |
| `werk/overleg.mjs` | Vraag update en de overdracht van werk: routes, voorvertoning en de ronde (SVC-61 tot en met SVC-64) | 274 |
| `werk/OVERSTAP.md` | De overstap van Linear naar het portaal | 88 |
| `klus/templates.mjs` | Nieuwe klus uit een taaktemplate | 115 |
| `scripts/intake-droogloop.mjs` | De droogloop van de intake over de Linear-intake (SVC-65) | 108 |
| `scripts/triage.mjs` | Het beheerscript van de triagezeef: schakelaars, stand en droogloop (SVC-60) | 36 |
| `scripts/werk.mjs` | Het beheerscript `npm run werk`: de schakelaars van Werk, de spiegel, de overstap en terug, de vergelijking met Linear (SVC-56, SVC-58) | 200 |
| `triage/routes.mjs`, `triage/ronde.mjs`, `triage/triagezeef.mjs`, `triage/bulkmail.mjs` | De triagezeef van Linear-team Service | 16, 119, 195, 232 |
| `werk/scherm.js` | Schermen van Service en het Dev-bord | 5067 (deel) |
| `server.mjs` | Host `service.` en `projecten.`, `WERK_PAD`, `STAGIAIR_ROUTES`, de route-aanroepen, het slot op Linear, zeven achtergrondtaken | 2411 (deel) |
| `app.js` | Linear-triage in Instellingen, Nieuwe klus op de klantpagina | 10624 (deel) |
| `hulp.mjs` | De module Werk per persoon uit | 87 (deel) |
| Migraties | `505`, `1020`, `1045`, `1080`, `1091`, `1099`, `1120`, `1121`, `1122`, `1126`, `1127`, `1128`, `1135`, `1137`, `1140`, `1168`, `1169`, `1170`, `1186`, `1222`, `1289`, `1298`, `1319`, `1336`, `1357`, `1370`, `1390`, `1431`, `1456`, `1510` | zie [gegevens.md](gegevens.md) |
| Toetsen | `werk/toets*.mjs` (12 bestanden: `werk/toets.mjs`, `toets-a`, `toets-b`, `toets-dev`, `toets-escalatie`, `toets-geencontract`, `toets-lezers`, `toets-service`, `toets-stagepool`, `toets-storing`, `toets-template`, `toets-troubleshoot`), `klus/toets.mjs`, `triage/toets.mjs` | zie [toetsen.md](toetsen.md) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:80`, `server.mjs:93`, `server.mjs:133`, `server.mjs:96-97`, `server.mjs:106`, `server.mjs:112`, `server.mjs:131-135`, `server.mjs:145`, `server.mjs:152` (imports); `server.mjs:243-252` (hosts en `WERK_PAD`); `server.mjs:327-331`, `server.mjs:337` (`STAGIAIR_ROUTES`); `server.mjs:585-587` (lezers); `server.mjs:1040`, `server.mjs:1047`, `server.mjs:1049`, `server.mjs:1053` (routes); `server.mjs:1220-1223` (`STATISCH`); `server.mjs:1337-1339`, `server.mjs:1584` (host; het manifest van Werk op `server.mjs:1597-1602` hoort sinds 21 december 2026 bij werk-scherm); `server.mjs:1715-1716` (slot); `server.mjs:2059`, `server.mjs:2084`, `server.mjs:2136`, `server.mjs:2147`, `server.mjs:2155`, `server.mjs:2160`, `server.mjs:2167`, `server.mjs:2203` (achtergrondtaken); `app.js:3135`, `app.js:8541-8554`, `app.js:8972-8990`.

Gelezen, helemaal: `werk/routes.mjs`, `werk/kern.mjs`, `werk/spiegel.mjs`, `werk/support.mjs`, `werk/storing.mjs`, `werk/escalatie.mjs`, `werk/escalatie-schakelaar.mjs`, `werk/troubleshoot.mjs`, `werk/uitleg.mjs`, `werk/aanvulling.mjs`, `werk/dubbel.mjs`, `werk/foto.mjs`, `werk/lezers.mjs`, `werk/partner.mjs`, `werk/push.mjs`, `werk/signalen.mjs`, `werk/stagepool.mjs`, `werk/terugkerend.mjs`, `werk/OVERSTAP.md`, `werk/werk.webmanifest`, `klus/templates.mjs`, `klus/toets.mjs`, `triage/routes.mjs`, `triage/ronde.mjs`; op 21 december 2026 ook `werk/overleg.mjs`, `scripts/intake-droogloop.mjs`, `scripts/triage.mjs` en de migratie 1168; de migraties 505, 1020, 1045, 1091, 1099, 1120, 1121, 1122, 1126, 1127, 1128, 1135, 1137, 1140, 1170, 1186, 1289, 1298, 1336, 1357, 1370, 1390, 1431, 1510.

Gelezen, deels: `triage/triagezeef.mjs` (1-60, 76-195) en `triage/bulkmail.mjs` (1-60, 100-115, 170-232); `werk/scherm.js` (279-688, 997-1700, 3219-3411, 4772-4946, 4947-5067); `server.mjs` (240-260, 327-350, 1110-1125, 1334-1345, 1550-1605, 2055-2210 en de regels die `grep` op `werk/`, `triage/` en `klus/` gaf); `app.js` (3125-3140, 8530-8555, 8965-8995); `CLAUDE.md` (753-764, 1922-1936, 2450-2600, 2782-2851, 3559-3588, 3650-3669); `docs/werk-fase1-dennie.md` (1-60, 158-170); op 21 december 2026: `werk/scherm.js` (416-420, 1244-1253, 3316-3331, 3404-3470), `werk/toets-service.mjs` (1-6, 214-218, 262-266 en `grep` op de routes), `server.mjs` (2143-2162, 1694), `CLAUDE.md` (2548-2558, 2800-2825), `klanten/routes.mjs` (174-190), `portaal/portaal.js` (1-6, 138-145), `docs/intake-droogloop-19dec.md` (1-25); de migraties 1080 (38-47), 1086 (1-18), 1169, 1222, 1319, 1344 (31), 1456; van de toetsbestanden alleen de kopregels; `package.json` (de toetsregels); `urenmcp/mcp.mjs` en de imports uit `werk/` in andere modules (alleen met `grep`).

Niet gelezen: `werk/projecten.mjs`, `werk/projecttaken.mjs` en de andere bestanden van Projecten en project-documenten (andere modules); `mail/gmail/index.mjs` (`supportConcept`), `gmail.mjs` (`bouwBericht`), `push.mjs` (`stuurPush`, `stilUur`), `privacyfilter.mjs`, `kantoor/zoekvraag.mjs`, `kantoor/linear.mjs`, `licentie/licentie.mjs` (`careMeldingUit`), `learning/kennis.mjs`, `zoek/zoek.mjs` (alleen als koppeling genoemd); `scripts/werk.mjs` buiten de lijst van opdrachten; de toetsbestanden regel voor regel; de plannen in `plannen/` waar de code naar verwijst (die staan buiten de repo).

## Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Vlag `werk` uit | Service bestaat voor niemand: elke route geeft 404, ook voor wie de rechten heeft | `werk/routes.mjs:116-118` |
| `werk.gebruiken` (admin, manager, medewerker, techlead) | Alle tickets en dev-items zien en na de overstap schrijven: aanpassen, toewijzen, opmerkingen, nieuwe tickets, bulk, oppakken, stagepool, storingen, Overig op support, de intake bekijken, Wie doet wat, het Dev-bord, het rooster lezen; een update vragen en een gevraagde update geven op werk van een ander (`werk/overleg.mjs:159`, `werk/overleg.mjs:206`) | `werk/routes.mjs:116-119`, `werk/routes.mjs:188-232`, `werk/routes.mjs:295`, `werk/routes.mjs:686`, `werk/support.mjs:330`, `werk/support.mjs:359`, `werk/storing.mjs:285`, `werk/escalatie.mjs:214`; rollen: `migraties/1020-werk.sql:132`, `migraties/1560-techlead-rechten.sql:30` |
| `werk.eigen` (stagiair) | Alleen de items op zijn eigen naam; een ander item geeft 404. Status, volgende stap, opvolgdatum en beoogde oplossing van zijn eigen item; opmerking, klantcontact, sluiten en heropenen, uren en timer, troubleshoot; een gevraagde update geven op werk op zijn naam (`werk/overleg.mjs:206`); een pooltaak niet zelf dichtzetten | `werk/routes.mjs:130`, `werk/routes.mjs:144`, `werk/routes.mjs:172-187`, `werk/routes.mjs:177`, `server.mjs:331`; rol: `migraties/1020-werk.sql:133` |
| `werk.beheren` (admin, manager, techlead) | Labels beheren, terugkerende tickets beheren, alle cijfers, een ticket naar Dev en terug zetten, de overdracht van werk | `werk/overleg.mjs:137`, `werk/overleg.mjs:226`, `werk/routes.mjs:216`, `werk/routes.mjs:651`, `werk/routes.mjs:710`, `werk/routes.mjs:738`; rollen: `migraties/1120-werk-labels.sql:20`, `migraties/1560-techlead-rechten.sql:29` |
| De eigenaar (`cc.eigenaar` met e-mail gelijk aan `EIGENAAR`) | Nieuwe klus, de Linear-triage, Troubleshoot als de stand `eigenaar` is | `klus/templates.mjs:70`, `triage/routes.mjs:8`, `werk/troubleshoot.mjs:146` |
| `cc.eigenaar` of de rol techlead | Het rooster van de supportdienst zetten; nooit het agent-account | `werk/escalatie.mjs:206`, `werk/escalatie.mjs:239` |
| `factuur.lezen` | Het lopende Care-contract met verbruik in het ticketdetail | `werk/routes.mjs:341-347` |
| `mail.gebruiken` met een grant op de mailbox | Het laatste mailbericht van het gesprek op Stand van zaken; anders alleen dat er een gesprek is | `werk/routes.mjs:51-64` |
| De rol partner | Geen tickets: alleen de routes van Projecten; in Mijn werk geen melding geen servicecontract; Troubleshoot 404 | `server.mjs:340-344`, `werk/routes.mjs:313`, `werk/troubleshoot.mjs:144` |
| De rol marketing | Troubleshoot 404 | `werk/troubleshoot.mjs:144` |
| Het agent-account | Geen toegang tot Service; geen rooster | `werk/routes.mjs:117`, `werk/escalatie.mjs:206` |
| De module Werk per persoon uit | De rechten die met `werk.` beginnen vallen weg | `hulp.mjs:55` |
| De host `service.` en `projecten.dztechnologies.dev` | Alleen de paden in `WERK_PAD` en `WERK_SCHIL`; de rest geeft 404. `/api/klus` en `/api/triage` staan er niet in | `server.mjs:249-251`, `server.mjs:1338-1339` |

## Functionaliteiten

Eén bestand per functionaliteit, in submappen van `functionaliteiten/` per onderdeel: `tickets/` (Mijn werk en tickets), `hulp-bij-een-ticket/` (kennis en AI), `supportmail/`, `storingen/`, `escalatie/`, `overzicht/` (teamoverzicht en signalen), `stagepool/`, `dev/`, `linear/` (de spiegel, de overstap en de triagezeef) en `overleg/` (Vraag update en de overdracht van werk, sinds 21 december 2026).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| SVC-01 | Toegang tot Service | achter de flag `werk` (false) | [svc-01-toegang-tot-service.md](functionaliteiten/tickets/svc-01-toegang-tot-service.md) |
| SVC-02 | Mijn werk | achter `werk` | [svc-02-mijn-werk.md](functionaliteiten/tickets/svc-02-mijn-werk.md) |
| SVC-03 | De ticketlijst Tickets | achter `werk` | [svc-03-de-ticketlijst-tickets.md](functionaliteiten/tickets/svc-03-de-ticketlijst-tickets.md) |
| SVC-04 | Tickets zoeken | achter `werk` | [svc-04-tickets-zoeken.md](functionaliteiten/tickets/svc-04-tickets-zoeken.md) |
| SVC-05 | Het ticketdetail | achter `werk` | [svc-05-het-ticketdetail.md](functionaliteiten/tickets/svc-05-het-ticketdetail.md) |
| SVC-06 | Stand van zaken | achter `werk` | [svc-06-stand-van-zaken.md](functionaliteiten/tickets/svc-06-stand-van-zaken.md) |
| SVC-07 | In het kort | achter `werk` | [svc-07-in-het-kort.md](functionaliteiten/tickets/svc-07-in-het-kort.md) |
| SVC-08 | Bijlagen uit Linear openen | achter `werk` | [svc-08-bijlagen-uit-linear-openen.md](functionaliteiten/tickets/svc-08-bijlagen-uit-linear-openen.md) |
| SVC-09 | Een nieuw ticket maken | achter `werk` en `werk.schrijver` (false) | [svc-09-een-nieuw-ticket-maken.md](functionaliteiten/tickets/svc-09-een-nieuw-ticket-maken.md) |
| SVC-10 | Tickets uit andere bronnen (`maakTicket`) | geen eigen flag; per aanroeper | [svc-10-tickets-uit-andere-bronnen.md](functionaliteiten/tickets/svc-10-tickets-uit-andere-bronnen.md) |
| SVC-11 | Een ticket aanpassen | achter `werk` en `werk.schrijver` | [svc-11-een-ticket-aanpassen.md](functionaliteiten/tickets/svc-11-een-ticket-aanpassen.md) |
| SVC-12 | Volgende stap, opvolgdatum en beoogde oplossing | achter `werk` en `werk.schrijver` | [svc-12-volgende-stap-opvolgdatum-en-beoogde-oplossing.md](functionaliteiten/tickets/svc-12-volgende-stap-opvolgdatum-en-beoogde-oplossing.md) |
| SVC-13 | Ik pak hem op | achter `werk` en `werk.schrijver` | [svc-13-ik-pak-hem-op.md](functionaliteiten/tickets/svc-13-ik-pak-hem-op.md) |
| SVC-14 | Sluiten en heropenen | achter `werk` en `werk.schrijver` | [svc-14-sluiten-en-heropenen.md](functionaliteiten/tickets/svc-14-sluiten-en-heropenen.md) |
| SVC-15 | Interne opmerking en bericht aan de klant | achter `werk` en `werk.schrijver`; aan de klant ook achter `klantportaal` (false) | [svc-15-interne-opmerking-en-bericht-aan-de-klant.md](functionaliteiten/tickets/svc-15-interne-opmerking-en-bericht-aan-de-klant.md) |
| SVC-16 | Foto bij een opmerking | achter `werk` en `werk.schrijver` | [svc-16-foto-bij-een-opmerking.md](functionaliteiten/tickets/svc-16-foto-bij-een-opmerking.md) |
| SVC-17 | Klantcontact vastleggen | achter `werk` en `werk.schrijver` | [svc-17-klantcontact-vastleggen.md](functionaliteiten/tickets/svc-17-klantcontact-vastleggen.md) |
| SVC-18 | Uren en timer op een ticket | achter `werk` | [svc-18-uren-en-timer-op-een-ticket.md](functionaliteiten/tickets/svc-18-uren-en-timer-op-een-ticket.md) |
| SVC-19 | Bulkacties | achter `werk` en `werk.schrijver` | [svc-19-bulkacties.md](functionaliteiten/tickets/svc-19-bulkacties.md) |
| SVC-20 | Labels beheren | lezen achter `werk`; beheren ook achter `werk.schrijver` | [svc-20-labels-beheren.md](functionaliteiten/tickets/svc-20-labels-beheren.md) |
| SVC-21 | Mail met mijn Claude | aan (een link in het scherm) | [svc-21-mail-met-mijn-claude.md](functionaliteiten/tickets/svc-21-mail-met-mijn-claude.md) |
| SVC-22 | Nieuwe klus uit een taaktemplate | aan; met `werk.schrijver` een ticket, anders een Linear-issue | [svc-22-nieuwe-klus-uit-een-taaktemplate.md](functionaliteiten/tickets/svc-22-nieuwe-klus-uit-een-taaktemplate.md) |
| SVC-23 | Terugkerende tickets beheren | achter `werk`; schrijven ook achter `werk.schrijver` | [svc-23-terugkerende-tickets-beheren.md](functionaliteiten/tickets/svc-23-terugkerende-tickets-beheren.md) |
| SVC-24 | Terugkerende tickets: de ronde | schaduw (flag `werk.terugkerend` false, `werk.terugkerend.schaduw` true) | [svc-24-terugkerende-tickets-de-ronde.md](functionaliteiten/tickets/svc-24-terugkerende-tickets-de-ronde.md) |
| SVC-25 | Kennissuggesties bij een ticket | achter `werk`, `learning` (false) en `learning.kennis` (true) | [svc-25-kennissuggesties.md](functionaliteiten/hulp-bij-een-ticket/svc-25-kennissuggesties.md) |
| SVC-26 | Leg uit met AI | achter `werk` en `werk.schrijver` | [svc-26-leg-uit-met-ai.md](functionaliteiten/hulp-bij-een-ticket/svc-26-leg-uit-met-ai.md) |
| SVC-27 | Troubleshoot | achter de instelling `troubleshoot` (beginwaarde `eigenaar`) | [svc-27-troubleshoot.md](functionaliteiten/hulp-bij-een-ticket/svc-27-troubleshoot.md) |
| SVC-28 | Maak kennisartikel uit Troubleshoot | als SVC-27 | [svc-28-maak-kennisartikel-uit-troubleshoot.md](functionaliteiten/hulp-bij-een-ticket/svc-28-maak-kennisartikel-uit-troubleshoot.md) |
| SVC-29 | Mail wordt ticket: de intake | schaduw (flag `werk.intake` false, `werk.intake.schaduw` true) | [svc-29-mail-wordt-ticket-de-intake.md](functionaliteiten/supportmail/svc-29-mail-wordt-ticket-de-intake.md) |
| SVC-30 | Ruis herkennen | aan, als deel van de intake en de brug | [svc-30-ruis-herkennen.md](functionaliteiten/supportmail/svc-30-ruis-herkennen.md) |
| SVC-31 | Heropenen bij een klantmail | achter de flag `werk.intake.heropen` (false) | [svc-31-heropenen-bij-een-klantmail.md](functionaliteiten/supportmail/svc-31-heropenen-bij-een-klantmail.md) |
| SVC-32 | Overig op support en Toch ticket | achter `werk`; Toch ticket ook achter `werk.schrijver` | [svc-32-overig-op-support-en-toch-ticket.md](functionaliteiten/supportmail/svc-32-overig-op-support-en-toch-ticket.md) |
| SVC-33 | De intake in de schaduw bekijken | achter `werk` | [svc-33-de-intake-in-de-schaduw-bekijken.md](functionaliteiten/supportmail/svc-33-de-intake-in-de-schaduw-bekijken.md) |
| SVC-34 | Antwoord klaarzetten | achter de flag `werk.antwoord` (false) | [svc-34-antwoord-klaarzetten.md](functionaliteiten/supportmail/svc-34-antwoord-klaarzetten.md) |
| SVC-35 | Monitoringmail vastleggen per apparaat | achter `werk.storing` (true) | [svc-35-monitoringmail-vastleggen-per-apparaat.md](functionaliteiten/storingen/svc-35-monitoringmail-vastleggen-per-apparaat.md) |
| SVC-36 | Apparaat koppelen aan klant, project en documentatie | aan, als deel van SVC-35 en SVC-37 | [svc-36-apparaat-koppelen-aan-klant-project-en-documentatie.md](functionaliteiten/storingen/svc-36-apparaat-koppelen-aan-klant-project-en-documentatie.md) |
| SVC-37 | Ticket na 30 minuten | achter `werk.storing.ticket` (true) | [svc-37-ticket-na-30-minuten.md](functionaliteiten/storingen/svc-37-ticket-na-30-minuten.md) |
| SVC-38 | Stil is dicht | achter `werk.storing.sluiten` (true) | [svc-38-stil-is-dicht.md](functionaliteiten/storingen/svc-38-stil-is-dicht.md) |
| SVC-39 | Storingen bekijken en doorsturen | achter `werk` en `werk.storing` | [svc-39-storingen-bekijken-en-doorsturen.md](functionaliteiten/storingen/svc-39-storingen-bekijken-en-doorsturen.md) |
| SVC-40 | Maak ticket bij een storing | achter `werk` en `werk.schrijver` | [svc-40-maak-ticket-bij-een-storing.md](functionaliteiten/storingen/svc-40-maak-ticket-bij-een-storing.md) |
| SVC-41 | Het rooster en Nog niet opgepakt | achter `werk` | [svc-41-het-rooster-en-nog-niet-opgepakt.md](functionaliteiten/escalatie/svc-41-het-rooster-en-nog-niet-opgepakt.md) |
| SVC-42 | De escalatieronde | flag `support.escalatie` begint false, migratie 1431 zet hem aan | [svc-42-de-escalatieronde.md](functionaliteiten/escalatie/svc-42-de-escalatieronde.md) |
| SVC-43 | Mail bij trap 3 | achter `support.escalatie.mail` (true) | [svc-43-mail-bij-trap-3.md](functionaliteiten/escalatie/svc-43-mail-bij-trap-3.md) |
| SVC-44 | De ochtendbundel van Triage | aan (geen eigen flag) | [svc-44-de-ochtendbundel-van-triage.md](functionaliteiten/escalatie/svc-44-de-ochtendbundel-van-triage.md) |
| SVC-45 | Wie doet wat | achter `werk` | [svc-45-wie-doet-wat.md](functionaliteiten/overzicht/svc-45-wie-doet-wat.md) |
| SVC-46 | Cijfers | achter `werk` | [svc-46-cijfers.md](functionaliteiten/overzicht/svc-46-cijfers.md) |
| SVC-47 | Push bij een ticket op je naam | schaduw (flag `werk.push` false, `werk.push.schaduw` true) | [svc-47-push-bij-een-ticket-op-je-naam.md](functionaliteiten/overzicht/svc-47-push-bij-een-ticket-op-je-naam.md) |
| SVC-48 | Het open werk als signaal voor andere schermen | aan (geen scherm hier) | [svc-48-het-open-werk-als-signaal.md](functionaliteiten/overzicht/svc-48-het-open-werk-als-signaal.md) |
| SVC-49 | Naar de stagepool | achter `werk`, `werk.schrijver` en `werk.stagepool` (true) | [svc-49-naar-de-stagepool.md](functionaliteiten/stagepool/svc-49-naar-de-stagepool.md) |
| SVC-50 | Oppakken en review | als SVC-49 | [svc-50-oppakken-en-review.md](functionaliteiten/stagepool/svc-50-oppakken-en-review.md) |
| SVC-51 | Melding na 30 dagen in de pool | als SVC-49 | [svc-51-melding-na-30-dagen-in-de-pool.md](functionaliteiten/stagepool/svc-51-melding-na-30-dagen-in-de-pool.md) |
| SVC-52 | Het Dev-bord | achter `werk` | [svc-52-het-dev-bord.md](functionaliteiten/dev/svc-52-het-dev-bord.md) |
| SVC-53 | Dev-velden en naar Dev en terug | achter `werk` en `werk.schrijver` | [svc-53-dev-velden-en-naar-dev-en-terug.md](functionaliteiten/dev/svc-53-dev-velden-en-naar-dev-en-terug.md) |
| SVC-54 | De Linear-spiegel | achter `werk`; schrijft niets meer met `werk.schrijver` aan | [svc-54-de-linear-spiegel.md](functionaliteiten/linear/svc-54-de-linear-spiegel.md) |
| SVC-55 | Bijlagen ophalen uit Linear | achter `werk` | [svc-55-bijlagen-ophalen-uit-linear.md](functionaliteiten/linear/svc-55-bijlagen-ophalen-uit-linear.md) |
| SVC-56 | De overstap en het slot op Linear | handmatig (script); het slot volgt `werk.schrijver` | [svc-56-de-overstap-en-het-slot-op-linear.md](functionaliteiten/linear/svc-56-de-overstap-en-het-slot-op-linear.md) |
| SVC-57 | De brug voor supportmail | achter `werk.brug` (true) en `werk.schrijver`; stopt met `werk.intake` | [svc-57-de-brug-voor-supportmail.md](functionaliteiten/linear/svc-57-de-brug-voor-supportmail.md) |
| SVC-58 | Vergelijken met Linear | handmatig (script) | [svc-58-vergelijken-met-linear.md](functionaliteiten/linear/svc-58-vergelijken-met-linear.md) |
| SVC-59 | Lezers na de overstap | volgt `werk.schrijver` | [svc-59-lezers-na-de-overstap.md](functionaliteiten/linear/svc-59-lezers-na-de-overstap.md) |
| SVC-60 | De triagezeef van Linear | achter `cc.triage` (false) en `cc.triage.live` (false); scherm verborgen na de overstap; beheerscript handmatig | [svc-60-de-triagezeef-van-linear.md](functionaliteiten/linear/svc-60-de-triagezeef-van-linear.md) |
| SVC-61 | Een update vragen (Vraag update) | achter `werk` en `werk.schrijver` | [svc-61-een-update-vragen.md](functionaliteiten/overleg/svc-61-een-update-vragen.md) |
| SVC-62 | Een gevraagde update geven | lezen achter `werk`; antwoorden ook achter `werk.schrijver` | [svc-62-een-gevraagde-update-geven.md](functionaliteiten/overleg/svc-62-een-gevraagde-update-geven.md) |
| SVC-63 | Een overdracht van werk plannen en bijstellen | lezen achter `werk`; schrijven ook achter `werk.schrijver` | [svc-63-een-overdracht-van-werk-plannen-en-bijstellen.md](functionaliteiten/overleg/svc-63-een-overdracht-van-werk-plannen-en-bijstellen.md) |
| SVC-64 | Een overdracht uitvoeren (de ronde) | achter `werk.schrijver` (false) en `werk.overdracht` (true) | [svc-64-een-overdracht-uitvoeren.md](functionaliteiten/overleg/svc-64-een-overdracht-uitvoeren.md) |
| SVC-65 | Droogloop van de intake | handmatig (script) | [svc-65-droogloop-van-de-intake.md](functionaliteiten/supportmail/svc-65-droogloop-van-de-intake.md) |

De beginwaarden van de flags komen uit de migraties; de stand in productie is `[onbekend]` (zie [open-vragen.md](open-vragen.md)).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen bestand `offline-en-toestellen.md`: offline en de servicewerker van de Werk-schil horen bij de module werk-scherm; de pushtoestellen bij Uren; Service gebruikt alleen `push_toestel.werk` (zie SVC-47). Het offline-gedrag van Vraag update staat in [koppelingen](koppelingen.md), in de rij Werk-scherm.

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/intake-droogloop.mjs` | `uitrol-en-bewaking` | 0 | 1 |
| `scripts/triage.mjs` | `uitrol-en-bewaking` | 0 | 1 |
| `scripts/werk.mjs` | `uitrol-en-bewaking` | 2 | 1 |
| `werk/overleg.mjs` | `projecten` | 0 | 4 |

- `scripts/intake-droogloop.mjs`: Beschreven op 21 december 2026 in SVC-65.
- `scripts/triage.mjs`: Beschreven op 21 december 2026 in SVC-60.
- `werk/overleg.mjs`: Beschreven op 21 december 2026 in SVC-61, SVC-62, SVC-63 en SVC-64.

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `werk/dubbel.mjs` | `projecten` | 0 | 2 |
| `werk/partner.mjs` | `projecten` | 0 | 1 |
| `werk/toets-klantoverzicht.mjs` | `projecten` | 0 | 1 |
| `werk/toets-partner.mjs` | `projecten` | 0 | 11 |
| `werk/werk.webmanifest` | `werk-scherm` | 0 | 2 |
