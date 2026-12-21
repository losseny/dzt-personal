# Module: Mail-kern

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Mail-kern is de basis van DZT Mail: mailboxen aanwijzen en met Gmail verbinden, mail ophalen met een sync-ronde, de lijst met mappen en tellers, een gesprek lezen, gelezen, bakken, Klaar en archiveren, het bord, de vaste regels, het mailfilter en de regeltabel, een gesprek aan een project, ticket of uren hangen, de werklijst met het vangnet en de relaties, push-toestellen en offline in Command. Alles loopt via een eigen router onder `/api/v1/` (`server.mjs:1607-1614`, `mail/routes.mjs:460`). De schermen staan in Command (`#mail`, `#werk`, `#gesprek/<id>`, `#relatie`, `#mail/bord`, `#mail/instellingen`, `#regels`) en in het losse venster `/mail` (`mailclient/`), dat op het portaal alleen voor de eigenaar bestaat (`server.mjs:1189`). Daarnaast staat in `gmail.mjs` een tweede Gmail-koppeling per persoon voor concepten en de handtekening.

## Afbakening en bestanden

Erbij: de facade `mail/routes.mjs` met alle routes onder `/api/v1/`; de Gmail-sync (`mail/gmail/`, `mail/gmail-dienst.mjs`, `mail/verzonden.mjs`); het pakket (`mail/domain.mjs`, `mail/mail-board.mjs`, `mail/mail-visibility.mjs`); bakken, regels, filter en regeltabel; werk en uren op een gesprek (`mail/werk.mjs`); de werklijst (`mail/werklijst.mjs`); de leesweergave (`mailweergave.js`); het losse venster (`mailclient/`); de tweede Gmail-koppeling (`gmail.mjs`); de datumhulp uit het Command Center (`mail/cc-datum.js`); sinds 21 december 2026 ook de beheerscripts `scripts/mail.mjs` en `scripts/mail-tekstherstel.mjs` en de toets `werklijst-toets.mjs`.

Niet erbij (zie [koppelingen](koppelingen.md)): de weging, mailacties, concepten, de conceptenstapel, Verstuur, Verwijder, AI-concepten, Je wacht op en de samenvatting (mail-weging-en-concepten); de dag uit een zin (`mail/cc-dagzin.js`, sinds 21 december 2026 bij mail-weging-en-concepten, MLW-46); de mailronde, koppelregel, projectlog, projectbijlage, het planblok en de todo's (mail-naar-werk); de chat en het teambord; Service (`support_bericht` lezen); het versturen van pushmeldingen; de agendakoppeling. Routes van die modules die in de facade staan, zijn hier beschreven voor zover de facade zelf iets doet (MLK-48 tot MLK-51).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `mail/routes.mjs` | De facade `/api/v1/`: actor, mailboxen, OAuth, lijst, gesprek, gelezen, archief, koppeling voor Claude, alle routes | 896 |
| `mail/domain.mjs` | Pakket: `AppError`, `uuid`, `once`, de service voor beoordelen en taken, `ingestMessage` | 220 |
| `mail/mail-board.mjs` | Pakket: banen en het bord | 73 |
| `mail/mail-visibility.mjs` | Welke berichten een kaart maken | 16 |
| `mail/gmail/index.mjs` | De Gmail-integratie: OAuth, sync, labels, archief, gelezen, factuurlabel, vangnet, bijlagen, support | 603 |
| `mail/gmail/client.mjs` | Het Google-verkeer met vaste endpoints, bundels en `GmailError` | 169 |
| `mail/gmail/normalize.mjs` | Een Gmail-bericht naar tekst, koppen, adressen, HTML en bijlagen | 148 |
| `mail/gmail/crypto.mjs` | Versleutelen van tokens (AES-256-GCM) | 26 |
| `mail/gmail-dienst.mjs` | De integratie ingericht voor het portaal, `syncRonde`, `wachttijd`, `metTransactie` | 77 |
| `mail/verzonden.mjs` | Verzonden eenmalig verder terug | 27 |
| `mail/bakken.mjs` | Bak kiezen, afzenderregel, Klaar | 82 |
| `mail/regels.mjs` | De vaste regels uit het CC | 141 |
| `mail/filter.mjs` | Het mailfilter | 48 |
| `mail/regeltabel.mjs` | De regeltabel en haar routes | 148 |
| `mail/werk.mjs` | Project, uren, ticket en Linear op een gesprek | 165 |
| `mail/werklijst.mjs` | Vangnet, werklijst, werkitems, relaties, Plan in agenda | 740 |
| `mail/cc-datum.js` | Datumhulp (gekopieerd uit het CC) | 95 |
| `mailweergave.js` | Berichttekst in stukken, links, de pure regels van de werklijst en de stapel | 598 |
| `mailclient/mail.html`, `mailclient/scherm.js`, `mailclient/mail.webmanifest` | Het losse venster `/mail` | 56, 306, 15 |
| `gmail.mjs` | De tweede Gmail-koppeling per persoon: concepten, handtekening, Verzonden, pdf-delen | 295 |
| `server.mjs` | De ingang `/api/v1/`, `maakMail`, `naKlaar`, `AGENT_ROUTES`, de regeltabelroutes, de taken `mail-sync`, `mail-filter`, `handtekening`, de statische bestanden | (deel) |
| `app.js` | De mailschermen van Command | (deel) |
| `dzt-schil.js` | Mail in het menu en de teller | (deel) |
| `mail/toets.mjs` | De gedeelde toets van de drie mailmodules | 3921 |
| `mail/weergave-toets.mjs` | Toets van `mailweergave.js` | 157 |
| `mail/gmail/toets-prullenbak.mjs` | Toets: concept in de prullenbak | 14 |
| `scripts/mail-tekstherstel.mjs` | Beheerscript: oude berichten eenmalig tekst en bijlagen herstellen (MLK-55) | 89 |
| `scripts/mail.mjs` | Beheerscript `npm run mail`: schakelaars en stand van DZT Mail, onder meer Verzonden verder terug (MLK-10) en de handtekening uit Gmail (MLK-53) | 207 |
| `werklijst-toets.mjs` | Toets van de pure regels van de werklijst in `mailweergave.js`, ook vanuit `toets.mjs:3029` (MLK-34) | 345 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:267-268` (portaal), `server.mjs:377-384` (agent), `server.mjs:461-466` (`naKlaar`, `maakMail`), `server.mjs:925` (regeltabel), `server.mjs:1188-1191` (`/mailweergave.js`, `/mail`, `/mail.js`, `/mail.webmanifest`), `server.mjs:1595` (Access voor Verstuur), `server.mjs:1607-1614` (de ingang), `server.mjs:1713-1714` (de twee Gmail-koppelingen), `server.mjs:1840-1856` (`mail-sync`), `server.mjs:1885` (`mail-filter`), `server.mjs:2262-2271` (`handtekening`); `app.js:368` en `app.js:533` (schermen en menu), `app.js:3060-3100` (Regels), `app.js:3319-3502` (lijst, bakken, Je wacht op), `app.js:4079-4416` (gesprek, bord, instellingen), `app.js:5334-5375` (offline), `app.js:5377-6370` (werklijst en relaties); `dzt-schil.js:678-718`, `dzt-schil.js:917` (menu en teller); `mcp-tools.mjs:283-302` (MCP).

Gelezen, helemaal: `mail/routes.mjs`, `mail/domain.mjs`, `mail/mail-board.mjs`, `mail/mail-visibility.mjs`, `mail/bakken.mjs`, `mail/filter.mjs`, `mail/regels.mjs`, `mail/regeltabel.mjs`, `mail/werk.mjs`, `mail/werklijst.mjs`, `mail/verzonden.mjs`, `mail/gmail-dienst.mjs`, `mail/gmail/index.mjs`, `mail/gmail/client.mjs`, `mail/gmail/normalize.mjs`, `mail/gmail/crypto.mjs`, `mail/gmail/toets-prullenbak.mjs`, `mail/cc-datum.js`, `mailclient/mail.html`, `mailclient/scherm.js`, `mailclient/mail.webmanifest`, `gmail.mjs`, `scripts/mail-tekstherstel.mjs` (21 december 2026).

Gelezen, deels: `mailweergave.js` (1-205, 420-597 en de functiekoppen); `mail/cc-dagzin.js` (1-217 koppen, 895-1000); `mail/toets.mjs` (1-30 en de koppen van de blokken); `mail/weergave-toets.mjs` (koppen); `server.mjs` (262-275, 370-390, 455-470, 600-615, 995-1002, 1188-1191, 1590-1620, 1664-1670, 1705-1730, 1835-1890, 2255-2275 en zoektreffers); `app.js` (528-536, 3060-3100, 3319-3525, 4079-4418, 5334-5423, 6164-6370 en zoektreffers); `dzt-schil.js` (674-718); `mcp-tools.mjs` (275-302); `hulp.mjs` (18-19, 45); `scripts/mail.mjs` (1-95, 165-207); `CLAUDE.md` (418-445, 1172-1182); `mail/toets.mjs` (3038-3082, voor MLK-55); `dag/routes.mjs` (145-153); de migraties 018, 105, 132, 1041, 1125, 1126 en de regels met de vlaggen en tabellen van deze module.

Niet gelezen: de bestanden van de andere mailmodules (zie [open-vragen](open-vragen.md)), `docs/mail/`, `werklijst-toets.mjs` buiten de kopregels (de kop is op 21 december 2026 gelezen), de gedeelde wachtrij van Command.

## Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `mail.gebruiken` (elke rol met een recht, `migraties/018-toegang-per-persoon.sql:12`; techlead, `migraties/1560-techlead-rechten.sql:16`) | DZT Mail openen; zonder dit recht 403 op elke route onder `/api/v1/` | `server.mjs:1608` |
| Een grant op de mailbox (`mailbox_grants`) | Lezen, tellen, een bak kiezen, Klaar, uren boeken; zonder grant 404 | `mail/routes.mjs:6-7`, `mail/domain.mjs:27-34`, `mail/bakken.mjs:13-21`, `mail/werk.mjs:113` |
| Grant met rol `editor` | Plannen, beoordelen, taken, project, ticket, werkitems, indelen, Plan in agenda, sync aanvragen, archiveren en gelezen in Gmail | `mail/domain.mjs:32`, `mail/mail-board.mjs:61`, `mail/werk.mjs:32`, `mail/werklijst.mjs:568`, `mail/werklijst.mjs:688`, `mail/routes.mjs:629`, `mail/routes.mjs:404`, `mail/routes.mjs:430` |
| Wie de mailbox verbond | Verbinden opnieuw, verbreken, folders kiezen | `mail/gmail/index.mjs:18-26` |
| `mail.beheer` (admin, techlead) | Een mailbox aanwijzen (eigen adres of support); de regeltabel; Linear koppelen voor de overstap | `mail/routes.mjs:567`, `mail/regeltabel.mjs:90`, `mail/werk.mjs:143`; rollen `migraties/105-mail-v1.sql:55`, `migraties/1560-techlead-rechten.sql:15` |
| `werk.gebruiken` | Een ticket uit Service koppelen en zoeken (na de overstap) | `mail/werk.mjs:128`, `mail/werk.mjs:142` |
| `notitie.schrijven` | Bewaar notitie op een werkitem | `mail/werklijst.mjs:561` |
| `uur.alle.lezen` | De uren van anderen op een gesprek zien | `mail/werk.mjs:80` |
| De eigenaar (adres `EIGENAAR`) | Projectmail en klantmail (met `cc.eigenaar`), projectvoorstellen, gelezen in Gmail, de koppeling voor Claude, oude systeemconcepten, Verstuur en Verwijder; todo's naar Done bij Klaar | `mail/routes.mjs:399-401`, `mail/routes.mjs:477`, `mail/routes.mjs:493`, `mail/routes.mjs:702`, `mail/routes.mjs:789-798`, `server.mjs:463` |
| Het agent-account | `cc.eigenaar` en `mail.gebruiken`; alleen `AGENT_ROUTES`; nooit HTML, nooit een voorstel naar Gmail, nooit een onbekend adres | `server.mjs:377-384`, `mail/routes.mjs:534`, `mail/routes.mjs:861-866` |
| Rollen stagiair, partner, marketing, klant | Geen rapport als bijlage aan een concept | `mail/routes.mjs:841` |
| Het portaal | Alleen `POST /api/v1/threads/:id/done`; `/mail` alleen voor de eigenaar | `server.mjs:267-268`, `server.mjs:1189` |

## Functionaliteiten

Meer dan dertig functionaliteiten: in `functionaliteiten/` per onderdeel in een submap: `toegang/`, `mailboxen-en-gmail/`, `lijst-en-gesprek/`, `regels/`, `werk-en-project/`, `werklijst/`, `toestellen/`, `mailvenster/`, `doorgegeven/` (routes in de facade met de logica in een andere module) en `gmail-concepten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MLK-01 | Toegang tot DZT Mail: de facade `/api/v1` en de mail-actor | aan | [mlk-01](functionaliteiten/toegang/mlk-01-toegang-de-facade-api-v1-en-de-mail-actor.md) |
| MLK-02 | Mailboxen en hun stand lezen | aan | [mlk-02](functionaliteiten/mailboxen-en-gmail/mlk-02-mailboxen-en-hun-stand-lezen.md) |
| MLK-03 | De eigen mailbox aanwijzen | aan | [mlk-03](functionaliteiten/mailboxen-en-gmail/mlk-03-de-eigen-mailbox-aanwijzen.md) |
| MLK-04 | De supportmailbox aanwijzen (alleen inname) | aan | [mlk-04](functionaliteiten/mailboxen-en-gmail/mlk-04-de-supportmailbox-aanwijzen-alleen-inname.md) |
| MLK-05 | Gmail verbinden (OAuth met bundels) | flag `mail.gmail` (false); alleen op de server zelf | [mlk-05](functionaliteiten/mailboxen-en-gmail/mlk-05-gmail-verbinden-oauth-met-bundels.md) |
| MLK-06 | De verbinding met Gmail verbreken | flag `mail.gmail` (false) | [mlk-06](functionaliteiten/mailboxen-en-gmail/mlk-06-de-verbinding-met-gmail-verbreken.md) |
| MLK-07 | Nu bijwerken | aan; werkt via de sync (flag `mail.gmail`) | [mlk-07](functionaliteiten/mailboxen-en-gmail/mlk-07-nu-bijwerken.md) |
| MLK-08 | Folders kiezen om te syncen | flag `mail.gmail` (false) | [mlk-08](functionaliteiten/mailboxen-en-gmail/mlk-08-folders-kiezen-om-te-syncen.md) |
| MLK-09 | De sync-ronde: mail uit Gmail ophalen | flag `mail.gmail` (false) | [mlk-09](functionaliteiten/mailboxen-en-gmail/mlk-09-de-sync-ronde-mail-uit-gmail-ophalen.md) |
| MLK-10 | Verzonden eenmalig verder terug aanvullen | aan, op verzoek met het script | [mlk-10](functionaliteiten/mailboxen-en-gmail/mlk-10-verzonden-eenmalig-verder-terug-aanvullen.md) |
| MLK-11 | Het scherm Mail-instellingen in Command | aan | [mlk-11](functionaliteiten/mailboxen-en-gmail/mlk-11-het-scherm-mail-instellingen-in-command.md) |
| MLK-12 | De lijst: mappen, tellers, zoeken en meer laden | aan; standaardscherm zolang `mail.werklijst` uit staat | [mlk-12](functionaliteiten/lijst-en-gesprek/mlk-12-de-lijst-mappen-tellers-zoeken-en-meer-laden.md) |
| MLK-13 | Een Gmail-folder als lijst | aan | [mlk-13](functionaliteiten/lijst-en-gesprek/mlk-13-een-gmail-folder-als-lijst.md) |
| MLK-14 | Een gesprek openen | aan | [mlk-14](functionaliteiten/lijst-en-gesprek/mlk-14-een-gesprek-openen.md) |
| MLK-15 | De HTML van een bericht | aan; geen scherm gevonden | [mlk-15](functionaliteiten/lijst-en-gesprek/mlk-15-de-html-van-een-bericht.md) |
| MLK-16 | Gelezen en ongelezen | aan | [mlk-16](functionaliteiten/lijst-en-gesprek/mlk-16-gelezen-en-ongelezen.md) |
| MLK-17 | Gelezen ook in Gmail (achter een vlag) | flag `mail.gelezen` (false) | [mlk-17](functionaliteiten/lijst-en-gesprek/mlk-17-gelezen-ook-in-gmail-achter-een-vlag.md) |
| MLK-18 | Een bak kiezen en de afzenderregel | aan | [mlk-18](functionaliteiten/lijst-en-gesprek/mlk-18-een-bak-kiezen-en-de-afzenderregel.md) |
| MLK-19 | Klaar en Heropen | aan; todo naar Done achter `mail.klaar_todo` (false) | [mlk-19](functionaliteiten/lijst-en-gesprek/mlk-19-klaar-en-heropen.md) |
| MLK-20 | Archiveren in Gmail bij Klaar (achter een vlag) | flag `mail.archief` (false) | [mlk-20](functionaliteiten/lijst-en-gesprek/mlk-20-archiveren-in-gmail-bij-klaar-achter-een-vlag.md) |
| MLK-21 | Je wacht op | aan | [mlk-21](functionaliteiten/lijst-en-gesprek/mlk-21-je-wacht-op.md) |
| MLK-22 | Het bord: banen en plannen | aan | [mlk-22](functionaliteiten/lijst-en-gesprek/mlk-22-het-bord-banen-en-plannen.md) |
| MLK-23 | Beoordelen en een persoonlijke taak | aan voor `local`; twee routes zonder scherm | [mlk-23](functionaliteiten/lijst-en-gesprek/mlk-23-beoordelen-en-een-persoonlijke-taak.md) |
| MLK-24 | Berichttekst in stukken, links en onderwerp | aan | [mlk-24](functionaliteiten/lijst-en-gesprek/mlk-24-berichttekst-in-stukken-links-en-onderwerp.md) |
| MLK-25 | De vaste regels uit het CC | aan, in de sync (flag `mail.gmail`) | [mlk-25](functionaliteiten/regels/mlk-25-de-vaste-regels-uit-het-cc.md) |
| MLK-26 | Het mailfilter: gevraagd, meelezen, reclame (achter een vlag) | schaduw (flag `mail.filter`, false) | [mlk-26](functionaliteiten/regels/mlk-26-het-mailfilter-achter-een-vlag.md) |
| MLK-27 | De regeltabel beheren | aan; een nieuwe regel begint in de schaduw | [mlk-27](functionaliteiten/regels/mlk-27-de-regeltabel-beheren.md) |
| MLK-28 | Een gesprek aan een project hangen | aan | [mlk-28](functionaliteiten/werk-en-project/mlk-28-een-gesprek-aan-een-project-hangen.md) |
| MLK-29 | Uren boeken op een gesprek | aan | [mlk-29](functionaliteiten/werk-en-project/mlk-29-uren-boeken-op-een-gesprek.md) |
| MLK-30 | Een gesprek aan een ticket of Linear-issue hangen | ticket via `portaalLeest`; Linear achter `mail.linear` (false) | [mlk-30](functionaliteiten/werk-en-project/mlk-30-een-gesprek-aan-een-ticket-of-linear-issue-hangen.md) |
| MLK-31 | Het vak Mail op project en klantkaart | aan, alleen de eigenaar | [mlk-31](functionaliteiten/werk-en-project/mlk-31-het-vak-mail-op-project-en-klantkaart.md) |
| MLK-32 | De koppeling voor Claude: zoeken, lezen en koppelen | aan | [mlk-32](functionaliteiten/werk-en-project/mlk-32-de-koppeling-voor-claude-zoeken-lezen-koppelen.md) |
| MLK-33 | Het vangnet: gelijk met Gmail | aan; de vergelijking vraagt `mail.gmail` | [mlk-33](functionaliteiten/werklijst/mlk-33-het-vangnet-gelijk-met-gmail.md) |
| MLK-34 | De werklijst lezen | aan op `#werk`; als standaardscherm achter `mail.werklijst` (false) | [mlk-34](functionaliteiten/werklijst/mlk-34-de-werklijst-lezen.md) |
| MLK-35 | Zelf indelen vanuit Nog niet beoordeeld | aan | [mlk-35](functionaliteiten/werklijst/mlk-35-zelf-indelen-vanuit-nog-niet-beoordeeld.md) |
| MLK-36 | Een actie op een werkitem | aan | [mlk-36](functionaliteiten/werklijst/mlk-36-een-actie-op-een-werkitem.md) |
| MLK-37 | Een werkitem ongedaan maken | aan | [mlk-37](functionaliteiten/werklijst/mlk-37-een-werkitem-ongedaan-maken.md) |
| MLK-38 | Andere tijden voor een afspraak | aan | [mlk-38](functionaliteiten/werklijst/mlk-38-andere-tijden-voor-een-afspraak.md) |
| MLK-39 | Plan in agenda | aan; vraagt de toestemming voor het potlood | [mlk-39](functionaliteiten/werklijst/mlk-39-plan-in-agenda.md) |
| MLK-40 | Werkblok vanuit de werklijst | aan voor de routes | [mlk-40](functionaliteiten/werklijst/mlk-40-werkblok-vanuit-de-werklijst.md) |
| MLK-41 | Herinnering bij Je wacht op | aan voor de route | [mlk-41](functionaliteiten/werklijst/mlk-41-herinnering-bij-je-wacht-op.md) |
| MLK-42 | Verstuurd en weggegooid volgen | aan, bij elke opvraag van de werklijst | [mlk-42](functionaliteiten/werklijst/mlk-42-verstuurd-en-weggegooid-volgen.md) |
| MLK-43 | Relaties zoeken en het relatiebeeld | aan | [mlk-43](functionaliteiten/werklijst/mlk-43-relaties-zoeken-en-het-relatiebeeld.md) |
| MLK-44 | Push: toestellen aanmelden | aan; vlag `cc.push.vraag` (false) wordt alleen getoond | [mlk-44](functionaliteiten/toestellen/mlk-44-push-toestellen-aanmelden.md) |
| MLK-45 | Offline in Command | aan | [mlk-45](functionaliteiten/toestellen/mlk-45-offline-in-command.md) |
| MLK-46 | De teller bij Mail in het menu | aan bij `command` | [mlk-46](functionaliteiten/toestellen/mlk-46-de-teller-bij-mail-in-het-menu.md) |
| MLK-47 | Het losse mailvenster `/mail` | aan; op het portaal alleen de eigenaar | [mlk-47](functionaliteiten/mailvenster/mlk-47-het-losse-mailvenster.md) |
| MLK-48 | Concepten en handtekeningen in de facade | aan; bijlagen altijd 409 | [mlk-48](functionaliteiten/doorgegeven/mlk-48-concepten-en-handtekeningen-in-de-facade.md) |
| MLK-49 | Conceptenstapel, Verstuur, Verwijder en Herstel in de facade | aan voor de routes | [mlk-49](functionaliteiten/doorgegeven/mlk-49-conceptenstapel-verstuur-verwijder-en-herstel-in-de-facade.md) |
| MLK-50 | AI-concept en mailactie ongedaan in de facade | aan voor de routes | [mlk-50](functionaliteiten/doorgegeven/mlk-50-ai-concept-en-mailactie-ongedaan-in-de-facade.md) |
| MLK-51 | Werk project bij (projectvoorstel) in de facade | aan, alleen de eigenaar | [mlk-51](functionaliteiten/doorgegeven/mlk-51-werk-project-bij-projectvoorstel-in-de-facade.md) |
| MLK-52 | De tweede Gmail-koppeling: concepten per persoon | aan na koppelen per persoon | [mlk-52](functionaliteiten/gmail-concepten/mlk-52-de-tweede-gmail-koppeling-concepten-per-persoon.md) |
| MLK-53 | De handtekening uit Gmail | aan, dagelijks | [mlk-53](functionaliteiten/gmail-concepten/mlk-53-de-handtekening-uit-gmail.md) |
| MLK-54 | Datumhulp uit het Command Center (gedeelde hulp) | aan als bibliotheek; het deel over `mail/cc-dagzin.js` is verplaatst naar MLW-46 | [mlk-54](functionaliteiten/gmail-concepten/mlk-54-een-dag-uit-een-zin-lezen-gedeelde-hulp.md) |
| MLK-55 | Oude berichten eenmalig tekst en bijlagen herstellen | aan, op verzoek met het script; stopt als `mail.gmail` uit staat | [mlk-55](functionaliteiten/mailboxen-en-gmail/mlk-55-oude-berichten-eenmalig-tekst-en-bijlagen-herstellen.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. Het deel van MLK-54 over `mail/cc-dagzin.js` is weggehaald; de beschrijving staat in MLW-46 (besluit Losseny, 21 december 2026: *"alles klopt"*). De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/mail-tekstherstel.mjs` | `uitrol-en-bewaking` | 0 | 1 |
| `scripts/mail.mjs` | `uitrol-en-bewaking` | 2 | 1 |
| `werklijst-toets.mjs` | `command` | 1 | 0 |

`scripts/mail-tekstherstel.mjs`: Beschreven op 21 december 2026 in MLK-55.

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `mail/cc-dagzin.js` | `mail-weging-en-concepten` | 1 | 0 |
