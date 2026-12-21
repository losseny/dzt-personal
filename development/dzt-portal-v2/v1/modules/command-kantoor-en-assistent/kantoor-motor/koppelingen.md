# Kantoor-motor: koppelingen

**Module:** [Kantoor-motor](kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

- **Kantoor-hulp** (`kantoor/dossier.mjs`, `kantoor/offerte-binnen.mjs`, `kantoor/prijsaanvraag.mjs`, `kantoor/feedback*.mjs`, `kantoor/dashboardkeuze.mjs`): de motor roept `maakOfferteUitMail`, `maakPrijsaanvragen`, `zoekOffertesBinnen`, `meldingOfferteBinnen`, `zoekAanvragen`, `meldingAanvraag`, `klantVoorAanvraag`, `dossierLijst`, `dossierRonde`, `maakOpvolgconcept` aan (`kantoor/motor.mjs:35-38`); de bronnen lezen `dossierLijst` voor het bureau van sales (`kantoor/bronnen.mjs:21`, `kantoor/bronnen.mjs:332`). De acties `offerte`, `prijsaanvraag` en `opvolgconcept` horen daar.
- **Command** (`app.js`): het scherm `#kantoor` (`app.js:10340-10622`), de microfoon en het voorlezen (`app.js:9988`, `app.js:10209-10292`), de doorsturing op het portaal (`app.js:111-143`).
- **Vandaag en dag** (`vandaag/`, `dag/`): het Chief-gesprek op Vandaag en de ballon op Open gebruiken `GET` en `POST /api/kantoor` (`app.js:6508-6860`, `app.js:7487-7501`); Open levert de rijen (`openRij`, `openRijen`, `server.mjs:604`) en leest de opener (`vandaag/open.mjs:529`); `vandaag/open.mjs` gebruikt `isIntern`, `zetRust`, `RUST_DAGEN`, `STIL_DAGEN` (`vandaag/open.mjs:12`, `kantoor/motor.mjs:32`, `kantoor/bronnen.mjs:18`); Je dag levert `jeDag`, `keurZin`, `zinPrompt` en `PRIVESPORT` (`kantoor/routes.mjs:24`, `kantoor/bronnen.mjs:14`) en gebruikt `KANTOOR`, `TELWOORD`, `getallenKloppen` (`vandaag/dag.mjs:16`); `vandaag/doorzet.mjs` gebruikt `maakIssue` en `mailRoep` (`vandaag/doorzet.mjs:20`, `vandaag/doorzet.mjs:23`); `dag/routes.mjs` levert het werkblok, het moment en wie genoemd wordt via de lezers (`server.mjs:633-635`) en gebruikt `mailRoep`, `STOP`, `zakelijkVoorChief` (`dag/routes.mjs:23`, `dag/routes.mjs:39`); `dag/denktank.mjs` en `dag/lijst.mjs` gebruiken de onderzoeker en de modelcontrole (`dag/denktank.mjs:17-18`, `dag/denktank.mjs:152`, `dag/lijst.mjs:15`). Het moment (`vandaag/moment.mjs`) levert `lees` en `ZAKELIJKE_TRAINING` (`kantoor/bronnen.mjs:15`); `vandaag/wie.mjs` levert `nietPassend` en `ROL` (`kantoor/werkwoord.mjs:20`).
- **Mail en communicatie** (`mail/`): alle vragen, concepten, Klaar, werkblokken en herinneringen gaan in het proces via `mail.route` (`mailRoep`, `kantoor/kern.mjs:891-900`). DZT Mail roept na Klaar `vervalZaak` aan (`mail/routes.mjs:151`). Het Kantoor gebruikt `workInboxMessageSql`, `TEKST_MAX`, `alleenInCc`, `nieuweTekst`, `lijktPrive` (`kantoor/bronnen.mjs:22-24`) en `meldingWijziging` (`kantoor/motor.mjs:37`). `mail/notion-todo.mjs` gebruikt `maakIssue` (`mail/notion-todo.mjs:20`); de tips gebruiken `maakGesprekTodo` (`kantoor/tips.mjs:26`).
- **Regels en ketens** (`ketens/`): `leesKetens` voor het bureau van de projectleider (`kantoor/bronnen.mjs:19`), `maakStap` en `vinkAf` na Ja (`kantoor/motor.mjs:29`); `ketens/routes.mjs` gebruikt `zetConcept` en `vergeetVragen` (`ketens/routes.mjs:13`, `ketens/routes.mjs:15`). Pak op op een kaart (`app.js:10394`).
- **Werk** (`werk/`): tickets lezen en schrijven na de overstap via `eigenWerk`, `portaalLeest`, `zoekWerk` (`kantoor/bronnen.mjs:26`) en `PUT /api/werk/:id`, `POST /api/werk/:id/opmerking` (`kantoor/linear.mjs:229`, `kantoor/linear.mjs:237`); `SCHRIJVER_VLAG` (`kantoor/motor.mjs:31`); `werk/lezers.mjs` gebruikt `COLLEGAS`, `leesService`, `leesToegewezen` (`werk/lezers.mjs:12`); ook `werk/projecten.mjs:14`, `werk/aanvulling.mjs:13`, `werk/projectnotitie.mjs:10`, `werk/troubleshoot.mjs:140`.
- **Kansen** (`opvolgen/`, `salesapp/`, `acquisitie/`): `POST /api/opvolgen` en `GET /api/opvolgen` in het proces (`server.mjs:604`, `server.mjs:633`); `keurActie`, `isDag`, `dagenTussen` (`kantoor/kern.mjs:9`); `salesapp/routes.mjs` gebruikt `openLeads` en `stilleKlanten` (`salesapp/routes.mjs:19-20`); `acquisitie` heeft een eigen tabel met een verwijzing naar `kantoor_lead` (`migraties/1065-acquisitie.sql:38`).
- **Offertes** (`sales.mjs`): `openOffertes` voor sales en calculator (`kantoor/bronnen.mjs:11`).
- **Geld** (`facturen.mjs`, `financien/`): `conceptFacturen`, `openstaandeFacturen` (`kantoor/bronnen.mjs:16`); het kwartaaldoel voor de tips (`server.mjs:1679`).
- **Uren** (`uren.mjs`): `fysiekePlek`, `PRIVE` (`kantoor/bronnen.mjs:12`); `teBeoordelen` wordt geïmporteerd maar niet gebruikt (`kantoor/bronnen.mjs:12`, `kantoor/bronnen.mjs:317`).
- **Klanten** (`klanten/`): `GET /api/klanten` in het proces voor stille klanten en Je dag (`server.mjs:633`); `klanten/nieuw.mjs` gebruikt `LEVERANCIERS`.
- **Notities** (`notities.mjs`): `meetingUuid` (`kantoor/routes.mjs:18`); `POST /api/notities`, `POST /api/notities/:id/aanvullen`, `GET /api/meeting` in het proces (`kantoor/routes.mjs:246`, `kantoor/routes.mjs:263-269`).
- **Groei** (`groei/`): `DZT_PROFIEL`, de leerlijnen en `inCanon`, `isNederlands` voor de tips (`kantoor/tips.mjs:21-23`); `groei/rapport.mjs` en `groei/leren.mjs` gebruiken `zakelijkVoorChief` en de onderzoeker.
- **Assistent en gesprek** (`scherm/`, `vraagdzt/`, `mcp-tools.mjs`): `isPrive` (`kantoor/tips.mjs:25`); de MCP-tool `board_tips` (`mcp-tools.mjs:406-414`); Vraag DZT in `vraagdzt/` vervangt Vraag DZT van oktober (`migraties/1344-vraagdzt.sql:8`). Vraag DZT van oktober (`kantoor/vraag.mjs` met `kantoor/dzt-voor-het-team.md`) hoort sinds 21 december 2026 bij Assistent en gesprek (ASS-50); het gebruikt van deze module `vraagClaudeStroom` uit `kantoor/motor.mjs` (`kantoor/vraag.mjs:106`) en `noemtKlant` en `verbodenWoorden` uit `kantoor/zoekvraag.mjs` (`kantoor/vraag.mjs:24`). Het toetsbestand `kantoor/toets-vraag.mjs` van deze module toetst die Vraag DZT.
- **Team en leren** (`learning/`): `learning/stof.mjs` gebruikt de onderzoeker. Het gebruik van `PROFIEL`, `inLearning`, `dagplan`, `isFitEigenaar` en `dagNL` door `kantoor/vraag.mjs` (`kantoor/vraag.mjs:19-23`) hoort sinds 21 december 2026 bij Assistent en gesprek (ASS-50).
- **Platform**: `eis`, `mag`, `audit`, `vlag` (`hulp.mjs`); `telModel`, `tokensVan` (`achtergrond.mjs`); `filterStap` (`privacyfilter.mjs`); `metRoute`, `modelVoor`, `foutSoort` (`ai-route.mjs`); `commandLink`, `stuurPush`, `STIL_VOOR`, `werkStil` (`push.mjs`); de mutatielaag en `elke` (`server.mjs`).
- **Leveranciers** (`kantoor/leveranciers.mjs`, KTM-48): gebruikt door `huisstijl/routes.mjs:22`, `klanten/nieuw.mjs:13`, `mail/regeltabel.mjs:10`, `ontvangst/ontvangst.mjs:18`, `orders/inkoopstatus.mjs:20`, `orders/inkooptaken.mjs:22`, `po/po.mjs:24`, `producten.mjs:10`.
- **Overige gebruikers van functies uit deze module**: `amex/amex.mjs:175` (`zakelijkVoorChief`), `content/routes.mjs:19`, `deel/kern.mjs:6`, `idee/kern.mjs:8` (`jsonUit`), `klus/templates.mjs:15` (`maakIssue`).
- **Portaal** (`portaal/portaal.js`): leest `GET /api/kantoor` en zegt Ja of Nee (`portaal/portaal.js:166`, `portaal/portaal.js:2067`, `portaal/portaal.js:2132`); `volgende/volgende.mjs:40` leest `GET /api/kantoor`.

## Scripts

`npm run kantoor` (flags, mailteam, tipsronde; `scripts/kantoor.mjs`), `npm run kantoor:bericht` (een bericht van een medewerker in zijn gesprek zetten, hooguit 6000 tekens; `scripts/kantoor-bericht.mjs:1-12`) en `npm run kantoor:leads` (import, lijst, verbonden, mislukt, opnieuw, terug, geaccepteerd, gestuurd, uitsluiten; `scripts/kantoor-leads.mjs:1-3`) staan in `scripts/`. `scripts/kantoor-bericht.mjs` is helemaal gelezen en beschreven in KTM-49; het gebruikt `isMedewerker` uit `kantoor/kern.mjs` en `openDb` uit `db.mjs` (`scripts/kantoor-bericht.mjs:6-7`). Het commentaar noemt als gebruiker een geplande Claude-taak buiten de repo voor de LinkedIn-lijst van marketing (`scripts/kantoor-bericht.mjs:2-3`). De andere twee scripts zijn alleen op de kop gelezen.

## Extern

| Wat | Waarheen en terug | Vindplaats |
|---|---|---|
| Claude CLI (`claude -p`) | Prompt via stdin, tekst terug; geen tools, geen MCP; Zoek uit met alleen WebSearch | `kantoor/motor.mjs:81-129`, `kantoor/motor.mjs:150-198` |
| Linear (`api.linear.app/graphql`) | Open issues lezen, issues zoeken, toewijzen, comment, nieuw issue, teruglezen; sleutel `linear-lezen` | `kantoor/bronnen.mjs:43`, `kantoor/bronnen.mjs:501`, `kantoor/linear.mjs:17-24`, `server.mjs:1716` |
| DZT Service (`service.dztechnologies.dev`) | Alleen de link in de statusvraag | `kantoor/linear.mjs:209`, `kantoor/linear.mjs:247` |
| LinkedIn | Alleen de vorm van een profieladres; er gaat niets heen | `kantoor/leads.mjs:4`, `kantoor/leads.mjs:11` |
| Notion | Via andere modules: ketens, todo's, deals | `kantoor/motor.mjs:29`, `kantoor/tips.mjs:435` |
| Gmail | Via DZT Mail: concepten en Klaar | `kantoor/motor.mjs:483-520` |
| Stemmodel (sherpa-onnx, Piper) | Lokaal op de server, geen dienst | `kantoor/stem.mjs:1-6` |

## Claude (MCP)

- `board_tips`: leest `GET /api/boardtips` (`mcp-tools.mjs:406-414`); de agent mag die route lezen (`server.mjs:380`).
- Geen MCP-tool voor `/api/kantoor` of `/api/vraag` gevonden in `AGENT_ROUTES` (`server.mjs:380-389`).
