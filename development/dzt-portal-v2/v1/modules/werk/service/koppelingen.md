# Service: koppelingen

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules: wat Service van hen gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| Uren | `uurInvoer` voor een uur op een ticket; de timer (`POST /api/timer`) | `werk/routes.mjs:10`, `werk/routes.mjs:774`, `werk/routes.mjs:787` |
| Care | `periodes` en `verdeling` voor het verbruik van een Care-contract in het detail | `werk/routes.mjs:11`, `werk/routes.mjs:345-346` |
| Projecten | Vraag update en de overdracht van werk (`werk/overleg.mjs`, sinds 21 december 2026 in Service: SVC-61 tot en met SVC-64) lezen en schrijven projecttaken en projecten: `projectstap` (eigenaar, `nog_naar_notion`), `project` (`leider_id`, `row_version`), `projectstap_opmerking`; de inboxmelding over een projecttaak of dev-item linkt naar Projecten | `werk/overleg.mjs:35-37`, `werk/overleg.mjs:107-109`, `werk/overleg.mjs:121`, `werk/overleg.mjs:215`, `werk/overleg.mjs:33` |
| Inbox | `inbox_meld` en `inbox_naam` voor Vraag update en de overdracht (soort `update`) | `werk/overleg.mjs:124`, `werk/overleg.mjs:175`, `werk/overleg.mjs:216` |
| Projecten | Vul aan met AI (`werk/aanvulling.mjs`): Service gebruikt alleen `verbodenVan` en `maskeer` | `werk/routes.mjs:18`, `werk/uitleg.mjs:7`, `werk/troubleshoot.mjs:26` |
| Projecten | `isPartnerRol` (geen melding geen contract voor een partner) | `werk/routes.mjs:19`, `werk/routes.mjs:313` |
| Werk-scherm | De Werk-schil: router, menu, offline, servicewerker; de Service-schermen staan erin. Offline: de open updatevragen (`GET /api/werkupdates`, SVC-62) staan in de lijst die altijd bewaard mag worden; Vraag update en de overdracht staan niet in de wachtrij en vragen dus verbinding (dit stond tot 21 december 2026 bij Projecten) | `werk/scherm.js:4947-5067`, `werk/offline.js:29-35`, `werk/offline.js:40` |
| Project-documenten | `projectdoc` voor In het kort, storingen en Troubleshoot | `werk/routes.mjs:370-385`, `werk/storing.mjs:101-126`, `werk/troubleshoot.mjs:171` |
| Mail-kern | De Gmail-sync vult `support_bericht`; `supportConcept` en `supportConceptBestaat` voor het antwoordconcept; `AUTOMATISCH` voor automatische antwoorden; `bouwBericht` en `handtekeningVan` | `werk/support.mjs:21`, `werk/support.mjs:23`, `werk/support.mjs:310`, `werk/support.mjs:318` |
| Mail-kern | `vraagClaudeCli` als model voor Leg uit en Troubleshoot | `werk/routes.mjs:114`, `werk/troubleshoot.mjs:139` |
| Kantoor | `vraagClaudeOnderzoek` (de onderzoeker van Troubleshoot); `neutraalMag`, `zoekvraagMag`, `zonderLinks`, `noemtKlant`; `COLLEGAS`, `leesService`, `maakIssue` | `werk/troubleshoot.mjs:24`, `werk/troubleshoot.mjs:140`, `werk/lezers.mjs:12`, `klus/templates.mjs:15` |
| Klanten | `ALGEMEEN` (freemail) en `importKoppeling` (de klant bij een afzender, ook in de droogloop van de intake); `naarProject` | `werk/support.mjs:22`, `server.mjs:1049`, `werk/spiegel.mjs:11`, `scripts/intake-droogloop.mjs:9`, `scripts/intake-droogloop.mjs:40-41` |
| Licentie | `careMeldingUit` en `careMeldingVastleggen`: een Care-melding gaat naar de licentielijst | `werk/support.mjs:29`, `werk/spiegel.mjs:16` |
| Learning | `kennis_item`, `KENNIS_VLAG`, `KENNIS_LINK`, `recordTekst`, `kennisLink`; `POST /api/learningkennisschrijf` voor het kennisartikel | `werk/support.mjs:25`, `werk/support.mjs:33`, `werk/troubleshoot.mjs:21-22`, `werk/troubleshoot.mjs:281` |
| Zoeken | `DOC.kennis_item` (de full-text-index); `GET /api/zoek` vanuit het scherm Zoeken | `werk/support.mjs:24`, `werk/scherm.js:650` |
| Privacyfilter | `bouwFilter`, `zetTerug` voor Troubleshoot | `werk/troubleshoot.mjs:23` |
| Push | `stuurPush`, `stilUur` | `werk/push.mjs:13`, `werk/escalatie.mjs:23` |
| Mail (planblok) | `feestdag` voor de werkdagen van de escalatie | `werk/escalatie.mjs:24` |
| Geheimen, klantportaal | `leesGeheim('smtp-relay')` en `stuurViaRelay` voor de mail bij trap 3 | `werk/escalatie.mjs:103-107` |
| Koppeling (Notion) | `leesNotionBron` voor de koppeling Linear-project naar DZT-project | `werk/spiegel.mjs:10`, `werk/spiegel.mjs:225` |
| Teambord | `teambord_modus` (afwezig) voor de vervanger | `werk/escalatie.mjs:77` |
| Mijn DZT | `klant_toegang` en de flag `klantportaal` voor een bericht aan de klant | `werk/routes.mjs:393-394`, `werk/routes.mjs:604-605` |
| Vraag DZT | `GET /api/werk/:id/weten` (Wat we al weten) en `POST /api/vraagdztduim` in het ticketdetail | `werk/scherm.js:1288`, `werk/scherm.js:1272` |
| Seizoen | `moeilijkheidVeld` en `GET /api/seizoen` op het ticket en Mijn werk | `werk/scherm.js:1034`, `werk/scherm.js:4848` |
| Beveiliging | het scherm Beveiliging hangt aan Wie doet wat (`#beveiliging`) | `werk/scherm.js:1400`, `werk/scherm.js:1485` |
| Deel | `share_target` in het manifest stuurt naar `POST /api/gedeeld` | `werk/werk.webmanifest:16-20`, `werk/scherm.js:4977-4983` |

## Andere modules: wat zij van Service gebruiken

| Module | Wat | Vindplaats van de import |
|---|---|---|
| Doorzetten (vandaag), Teamticket (mail-naar-werk), Care-reis en Care-rapport, Deel, Securitybot, Mijn DZT (demo) | `maakTicket` | `vandaag/doorzet.mjs`, `mail/notion-todo.mjs`, `care/ronde.mjs`, `care/rapport.mjs`, `deel/routes.mjs`, `beveiliging/bot.mjs`, `klantportaal/demo.mjs` |
| Learning | `mijnWerk` en `poolVoor` voor het dagplan; `pakOp` | `learning/dagplan.mjs`, `learning/routes.mjs` |
| Dag, Team (Je dag), Teambord, Wie is waar, HR | `leesOpenWerk`, `radar`, `perPersoon`, `isOver`, `werkHref`; `klaarWerk`, `leesServiceWerk`, `wachtOpJou` | `dag/routes.mjs`, `team/jedag.mjs`, `teambord/routes.mjs`, `wieiswaar/routes.mjs`, `hr/cijfers.mjs` |
| Kantoor, DZT Mail | `eigenWerk`, `zoekWerk`, `portaalLeest`; `SCHRIJVER_VLAG` | `kantoor/bronnen.mjs`, `kantoor/motor.mjs`, `mail/werk.mjs` |
| Klanten | `TEAM`, `CARE_SQL`, `GEEN_CONTRACT_SQL`, `volgendeVervaldag`, `GRENS`, `KORT_SQL`, `werkMinuten`, `SERVICE_URL`; `voegKlantenSamen` uit `werk/dubbel.mjs` | `klanten/team.mjs`, `klanten/routes.mjs`, `klanten/inkoop.mjs` |
| Team-MCP | `TEAM`, `GEEN_CONTRACT_TEKST`; de tools roepen `GET /api/werk`, `GET /api/werk/:id`, `PUT /api/werk/:id`, `POST /api/werk`, `POST /api/werk/:id/opmerking`, `POST /api/werk/:id/uren` en `GET /api/mijnwerk` aan | `urenmcp/mcp.mjs:235`, `urenmcp/mcp.mjs:363`, `urenmcp/mcp.mjs:542-607`, `urenmcp/mcp.mjs:664-698`, `urenmcp/mcp.mjs:1125` |
| Uren-app | `werkPushStand` (de keuze Service per toestel) | `urenapp/routes.mjs` |
| Vandaag | `meldingUit` | `vandaag/open.mjs` |
| Vraag DZT | `kennisVoor`, `kennisWoorden` | `vraagdzt/vraag.mjs` |
| Licentie, Beveiliging | `relayMail`; `dienstNu` en `CARE_SQL` | `licentie/licentie.mjs`, `beveiliging/melding.mjs`, `beveiliging/bot.mjs` |
| Seizoen, Sectie, Zoeken, Reis | `DICHT`, `DICHT_SQL`, `amsterdam`, `WERK_VLAG` | `seizoen/routes.mjs`, `sectie/sectie.mjs`, `zoek/zoek.mjs`, `klanten/reis.mjs` |
| Pakbon, inkooporder, ontvangst, oplevering, documenten, eigen todo | `WERK_VLAG` | `pakbon/pakbon.mjs`, `inkooporder/inkooporder.mjs`, `ontvangst/ontvangst.mjs`, `oplevering/oplevering.mjs`, `documenten/routes.mjs`, `eigentodo/routes.mjs` |
| Sales, nieuwe klant | `zelfdeProject`, `geenDubbel` uit `werk/dubbel.mjs` | `sales.mjs`, `klanten/nieuw.mjs`, `server.mjs:880` |
| Uitrol-en-bewaking | `scripts/werk.mjs` (overstap, vergelijk, schakelaars) | `scripts/werk.mjs:42-47` |
| Portaal (Home) | De knop Vraag update bij de radar roept `POST /api/werkupdate` aan (SVC-61) | `portaal/portaal.js:143` |
| Command | Linear-triage in Instellingen; Nieuwe klus op de klantpagina | `app.js:3135`, `app.js:8972-8990` |

De lijst van imports komt uit `grep` op `from '../werk/` in de repo; wat elke afnemer ermee doet, is niet gelezen `[onbekend]`.

## Extern

| Dienst | Wat gaat erheen en terug | Vindplaats |
|---|---|---|
| Linear (`api.linear.app`) | Lezen: issues, projecten, mijlpalen, de intake van team Service; bijlagen via GET op `uploads.linear.app`; de twee droogloopscripts lezen alleen (`scripts/intake-droogloop.mjs:17-27`, `scripts/triage.mjs:19-22`). Schrijven: alleen de triagezeef (`issueUpdate` naar de geannuleerde status) en Nieuwe klus voor de overstap; na de overstap weigert het slot elke mutation | `werk/spiegel.mjs:50-56`, `werk/spiegel.mjs:129-131`, `triage/ronde.mjs:22-28`, `triage/ronde.mjs:95`, `klus/templates.mjs:106`, `werk/spiegel.mjs:30-36` |
| Gmail (via mail-kern) | Een concept in de supportmailbox; nooit versturen | `werk/support.mjs:318` |
| Workspace-relay (SMTP) | De mail bij trap 3 | `werk/escalatie.mjs:102-108` |
| Web Push (via `push.mjs`) | Push bij een ticket op je naam en bij een escalatie | `werk/push.mjs:46`, `werk/escalatie.mjs:94` |
| Notion (lezen) | De koppeling Linear-project naar DZT-project | `werk/spiegel.mjs:224-239` |
| Het model (Claude CLI) en de onderzoeker met WebSearch | Leg uit met AI en Troubleshoot | `werk/routes.mjs:114`, `werk/troubleshoot.mjs:139-140` |
| GitHub | Alleen een link op een dev-item; het portaal schrijft nooit naar GitHub | `werk/routes.mjs:220-224` |
| claude.ai | De knop Mail met mijn Claude opent een nieuwe vraag | `werk/scherm.js:1235` |

Hard in de code staan de adressen van de Service-host, de Linear-workspace en de supportadressen (`werk/escalatie.mjs:94`, `werk/push.mjs:46`, `werk/lezers.mjs:16`, `werk/routes.mjs:396`, `werk/support.mjs:32`, `werk/support.mjs:51`; adressen niet overgenomen).

## Claude (MCP)

Service heeft geen eigen MCP-tools. De tools van de Team-MCP die Service gebruiken (`mijn_werk`, `werk_zoeken`, `werk_lezen`, `werk_bijwerken`, `werk_opmerking`, `ticket_mail_voorbereiden`, `ticket_maken`, `ticket_naar_sales`) staan in `urenmcp/mcp.mjs` (zie [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md)) en horen bij de module Team-MCP.
