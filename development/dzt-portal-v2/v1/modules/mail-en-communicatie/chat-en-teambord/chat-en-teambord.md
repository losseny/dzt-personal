# Module: Chat en teambord

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De chat laat collega's van DZT berichten sturen in een gesprek met één collega of in een groep met een naam, met reacties, draadjes,
"is aan het typen", gelezen, @naam en een melding in de inbox. Alleen wie in een gesprek zit, leest het. Achter vlaggen kan iemand in
een gesprek met één collega zijn scherm delen en kan een groep koppelbaar worden gemaakt zodat de eigenaar haar lokaal via Claude
leest. De chat staat in de Werk-schil (`/werk#chat`, op `service.`, `projecten.` en het portaal). Het teambord toont op `portaal#team`
per collega plek, modus en "bezig met", laat iedereen zijn eigen modus zetten (Focus, In gesprek, Onderweg, Afwezig), waarschuwt in de
chat als een collega in focus zit, kent Dringend en een Morning sync. Elke minuut ruimt het afgelopen modi op, na een focus met een samenvatting per push.

## Afbakening en bestanden

Erbij: de routes van `chat/` en `teambord/`, hun tabellen en triggers, de ronde `teambord`, de schakelaar, het scherm Chat in
`werk/scherm.js`, het teamborddeel van het scherm Team in `portaal/portaal.js`, de teller en het chat-icoon in `dzt-schil.js` en de twee
MCP-tools `chat_groepen` en `chat_lezen`.

Niet erbij (zie [koppelingen](koppelingen.md)): de inbox en het berichtencentrum (`inbox/`, module `zoeken-en-inbox`), de plek en de
agenda van vandaag per collega (`kantoorscherm/`, module `profiel-en-team`), de profielen en de rest van het scherm Team
(module `profiel-en-team` en `home`), de supportdienst en de escalatie (`werk/escalatie.mjs`, module Werk), het pushsysteem (`push.mjs`),
het privacyfilter, de eigen todo's en de feedback die via de chat doorvraagt.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `chat/routes.mjs` | Alle routes van de chat: lijst, gesprek, bericht, gelezen, typen, reacties, draadjes, opruimen, scherm delen, koppelbaar en de leesroutes voor Claude | 303 |
| `chat/toets.mjs` | Moduletoets van de chat | 327 |
| `teambord/routes.mjs` | Routes van het teambord, de tegel (`tegelVan`), de Morning sync (`syncVan`), `focusVan`, `dringend` en de ronde (`teambordRonde`) | 241 |
| `teambord/schakelaar.mjs` | Het script `npm run teambord` om de vlaggen te zetten | 22 |
| `teambord/toets.mjs` | Moduletoets van het teambord | 149 |
| `migraties/1081-chat.sql` | `chat_gesprek`, `chat_lid`, `chat_bericht`, de inbox-trigger | 47 |
| `migraties/1207-chat-noemen.sql` | @naam in de trigger | 21 |
| `migraties/1346-scherm-delen.sql` | `scherm_sessie`, vlag `scherm.delen` | 24 |
| `migraties/1380-teambord-modus.sql` | `teambord_modus`, vlaggen `teambord` en `teambord.team` | 24 |
| `migraties/1436-chat-koppelbaar.sql` | Kolommen voor koppelbaar, vlag `chat.koppeling` | 13 |
| `migraties/1439-chat-slack.sql` | `chat_bericht.ouder_id`, `chat_reactie` | 20 |
| `server.mjs` | Import en aanmaak van de routes, de ronde, `teambord` in `/api/ik`, de paden per host en rol | 2411 (deel) |
| `werk/scherm.js` | Het scherm Chat en scherm delen | 5067 (deel) |
| `portaal/portaal.js` | Teambord op het scherm Team, Morning sync, doorsturen van `#chat` | 2827 (deel) |
| `dzt-schil.js` | Chat in het menu, de teller en het chat-icoon | 1428 (deel) |
| `mcp-tools.mjs` | `chat_groepen` en `chat_lezen` | 708 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:146-147` (import), `server.mjs:652` (aanmaak teambord),
`server.mjs:667` (`teambord` in `/api/ik`), `server.mjs:1028-1029` (routes erbij), `server.mjs:2131-2135` (ronde), `server.mjs:250`
(chat in `WERK_PAD`), `server.mjs:267` (teambord in `PORTAAL_PAD`), `server.mjs:328` (chat voor de stagiair), `server.mjs:392`
(`chatkoppeling` nooit voor de agent); `werk/scherm.js:4455-4770`, `werk/scherm.js:4949`, `werk/scherm.js:4995`, `werk/scherm.js:5006`;
`portaal/portaal.js:1372-1465`, `portaal/portaal.js:2788`; `dzt-schil.js:684`, `dzt-schil.js:719-729`, `dzt-schil.js:917`,
`dzt-schil.js:985-1005`; `mcp-tools.mjs:56`, `mcp-tools.mjs:610-640`; `mcp.mjs:274`.

Gelezen, helemaal: `chat/routes.mjs`, `teambord/routes.mjs`, `teambord/schakelaar.mjs`, de zes migraties hierboven.
Gelezen, deels: `server.mjs` (244-276, 325-344, 380-392, 645-670, 1028-1029, 1553-1558, 1588-1589, 1738-1745, 2120-2136);
`werk/scherm.js` (4440-4770, 4945-4960, 4995, 5006, 4789); `portaal/portaal.js` (1370-1470, 1650-1665, 2785-2790);
`dzt-schil.js` (680-686, 714-730, 917, 985-1005); `mcp-tools.mjs` (50-58, 608-645); `inbox/inbox.js` (56-111, 285-344 gezocht);
`hulp.mjs` (8-22, 33); `push.mjs` (16, 70-73, 101); `kantoorscherm/aanwezig.mjs` (14-29, 45-48); `werk/escalatie.mjs` (75-81);
`werk/offline.js` (30-42); `fit/routes.mjs` (17); `migraties/1080-inbox.sql` (25-34); `CLAUDE.md` (3535-3560, 3645-3700);
`docs/handboek/moduleoverzicht.md` (44, 48); de toetsbestanden alleen op de kopregels van de blokken.
Niet gelezen: `kantoorscherm/routes.mjs` behalve `leesTeamVandaag` op regel 87-90, `team/jedag.mjs`, `werk/signalen.mjs` en
`werk/projectauto.mjs` (alleen de koppen van de functies die het teambord gebruikt), `privacyfilter.mjs`, `inbox/inbox.js` in zijn geheel,
`werk/werk.html` (alleen de opmaak, regels 254-276 gezien), de plannen in `plannen/` waar de code naar verwijst (die staan buiten de repo).

Er is geen bestand `offline-en-toestellen.md`: de chat en het teambord worden op het toestel niet bewaard (`werk/offline.js:37-42` noemt
geen pad van deze module); de pushtoestellen die Dringend en de ronde gebruiken staan in [koppelingen](koppelingen.md).

## Wie mag wat

Welke rollen en e-mailadressen in productie bestaan, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Teamlid voor de chat (`TEAM`): actief, rol niet `agent`, `partner`, `marketing`, `klant` of `kantoorscherm`, e-mail eindigt op `@dztechnologies.nl` | De lijst van gesprekken lezen, een gesprek beginnen, als collega gekozen worden | `chat/routes.mjs:23`, `chat/routes.mjs:35-38`, `chat/routes.mjs:177` |
| Lid van een gesprek (en teamlid) | Het gesprek lezen en verversen, schrijven, gelezen zetten, typen, reageren, in een draadje antwoorden; ook de eigenaar alleen als lid | `chat/routes.mjs:40-44` |
| Lid van een gesprek met één collega, met `scherm.delen` aan | Scherm delen of meekijken | `chat/routes.mjs:51-52`, `chat/routes.mjs:118-122` |
| Lid van een groep met een naam en minstens drie leden, met `chat.koppeling` aan | De groep koppelbaar maken of dat weghalen | `chat/routes.mjs:214-219` |
| De eigenaar, lokaal (`ik.lokaal`), met `cc.eigenaar`, nooit de agent, met `chat.koppeling` aan | Koppelbare groepen waar hij lid van is lezen via `GET /api/chatkoppeling` en de MCP | `chat/routes.mjs:76-79`, `fit/routes.mjs:17`, `server.mjs:392` |
| De agent (`ik.agent`) | Niets in de chat of op het teambord: 404 | `chat/routes.mjs:36`, `chat/routes.mjs:41`, `teambord/routes.mjs:160`, `teambord/routes.mjs:179`, `teambord/routes.mjs:201` |
| De rol stagiair op `app.dztechnologies.dev` | De chatroutes staan in `STAGIAIR_ROUTES`; `teambord` en `chatkoppeling` niet | `server.mjs:328`, `server.mjs:1589` |
| De rol partner | Geen chat: niet in `PARTNER_ROUTES` en niet in `TEAM` | `server.mjs:339-344`, `server.mjs:1554-1557`, `chat/routes.mjs:23` |
| Wie het bord heeft (`bordAan`): in de kring (niet `agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`), vlag `teambord` aan en daarbij de eigenaar, `teambord.team` of `teambord.account:<id>` | Het teambord lezen, de eigen modus zetten, de Morning sync, Chat in het menu, de teller en het chat-icoon; alleen wie het bord heeft, staat erop | `teambord/routes.mjs:38-41`, `teambord/routes.mjs:107-112`, `hulp.mjs:13-15`, `server.mjs:667`, `dzt-schil.js:684` |
| Een stagiair die naar het bord kijkt | Geen project bij "bezig met"; in de Morning sync van een ander geen project, klant, titel of taak | `teambord/routes.mjs:173`, `teambord/routes.mjs:65`, `teambord/routes.mjs:86-95`, `teambord/routes.mjs:197` |
| De eigenaar op het teambord | Ziet in de Morning sync het aantal eigen to-do's (met `TODO_VLAG` aan) | `teambord/routes.mjs:191-194` |
| Host | De chat staat in `WERK_PAD` (service., projecten., het portaal); `teambord` en `teambordsync` in `PORTAAL_PAD` | `server.mjs:250`, `server.mjs:267`, `server.mjs:276` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| CHT-01 | Toegang tot de chat | aan | [cht-01-toegang-tot-de-chat.md](functionaliteiten/cht-01-toegang-tot-de-chat.md) |
| CHT-02 | Gesprekken en collega's lezen | aan | [cht-02-gesprekken-en-collegas-lezen.md](functionaliteiten/cht-02-gesprekken-en-collegas-lezen.md) |
| CHT-03 | Een gesprek beginnen | aan | [cht-03-een-gesprek-beginnen.md](functionaliteiten/cht-03-een-gesprek-beginnen.md) |
| CHT-04 | Een gesprek openen en verversen | aan | [cht-04-een-gesprek-openen-en-verversen.md](functionaliteiten/cht-04-een-gesprek-openen-en-verversen.md) |
| CHT-05 | Een bericht schrijven | aan | [cht-05-een-bericht-schrijven.md](functionaliteiten/cht-05-een-bericht-schrijven.md) |
| CHT-06 | Gelezen zetten en zien wie las | aan | [cht-06-gelezen-zetten-en-zien-wie-las.md](functionaliteiten/cht-06-gelezen-zetten-en-zien-wie-las.md) |
| CHT-07 | Melding in de inbox bij een nieuw bericht | aan | [cht-07-melding-in-de-inbox-bij-een-nieuw-bericht.md](functionaliteiten/cht-07-melding-in-de-inbox-bij-een-nieuw-bericht.md) |
| CHT-08 | Een collega noemen met @naam | aan | [cht-08-een-collega-noemen-met-naam.md](functionaliteiten/cht-08-een-collega-noemen-met-naam.md) |
| CHT-09 | Reageren met een emoji | aan | [cht-09-reageren-met-een-emoji.md](functionaliteiten/cht-09-reageren-met-een-emoji.md) |
| CHT-10 | Draadjes | aan | [cht-10-draadjes.md](functionaliteiten/cht-10-draadjes.md) |
| CHT-11 | Is aan het typen | aan | [cht-11-is-aan-het-typen.md](functionaliteiten/cht-11-is-aan-het-typen.md) |
| CHT-12 | Een jaar bewaren: oude berichten opruimen | aan | [cht-12-een-jaar-bewaren-oude-berichten-opruimen.md](functionaliteiten/cht-12-een-jaar-bewaren-oude-berichten-opruimen.md) |
| CHT-13 | Scherm delen starten en stoppen | flag `scherm.delen` (false) | [cht-13-scherm-delen-starten-en-stoppen.md](functionaliteiten/cht-13-scherm-delen-starten-en-stoppen.md) |
| CHT-14 | Meekijken: de signalen tussen twee browsers | flag `scherm.delen` (false) | [cht-14-meekijken-de-signalen-tussen-twee-browsers.md](functionaliteiten/cht-14-meekijken-de-signalen-tussen-twee-browsers.md) |
| CHT-15 | Een groep koppelbaar maken voor Claude | flag `chat.koppeling` (false) | [cht-15-een-groep-koppelbaar-maken-voor-claude.md](functionaliteiten/cht-15-een-groep-koppelbaar-maken-voor-claude.md) |
| CHT-16 | Claude leest koppelbare groepen | flag `chat.koppeling` (false) | [cht-16-claude-leest-koppelbare-groepen.md](functionaliteiten/cht-16-claude-leest-koppelbare-groepen.md) |
| CHT-17 | Het scherm Chat in Werk | aan | [cht-17-het-scherm-chat-in-werk.md](functionaliteiten/cht-17-het-scherm-chat-in-werk.md) |
| CHT-18 | Chat in het menu, de teller en het chat-icoon | flag `teambord` (false) | [cht-18-chat-in-het-menu-de-teller-en-het-chat-icoon.md](functionaliteiten/cht-18-chat-in-het-menu-de-teller-en-het-chat-icoon.md) |
| CHT-19 | Wie het teambord heeft | flags `teambord`, `teambord.team` (false) en `teambord.account:<id>` | [cht-19-wie-het-teambord-heeft.md](functionaliteiten/cht-19-wie-het-teambord-heeft.md) |
| CHT-20 | De tegels van het teambord lezen | flag `teambord` (false) | [cht-20-de-tegels-van-het-teambord-lezen.md](functionaliteiten/cht-20-de-tegels-van-het-teambord-lezen.md) |
| CHT-21 | De eigen modus zetten | flag `teambord` (false) | [cht-21-de-eigen-modus-zetten.md](functionaliteiten/cht-21-de-eigen-modus-zetten.md) |
| CHT-22 | Focus zien in de chat | flag `teambord` (false) | [cht-22-focus-zien-in-de-chat.md](functionaliteiten/cht-22-focus-zien-in-de-chat.md) |
| CHT-23 | Dringend bij een collega in focus | flag `teambord` (false) | [cht-23-dringend-bij-een-collega-in-focus.md](functionaliteiten/cht-23-dringend-bij-een-collega-in-focus.md) |
| CHT-24 | De ronde van het teambord: afgelopen modus weg en samenvatting na focus | aan (taak zonder vlag) | [cht-24-de-ronde-van-het-teambord.md](functionaliteiten/cht-24-de-ronde-van-het-teambord.md) |
| CHT-25 | Morning sync | flag `teambord` (false) | [cht-25-morning-sync.md](functionaliteiten/cht-25-morning-sync.md) |
| CHT-26 | Het teambord op het scherm Team | flag `teambord` (false) | [cht-26-het-teambord-op-het-scherm-team.md](functionaliteiten/cht-26-het-teambord-op-het-scherm-team.md) |
| CHT-27 | De schakelaar van het teambord op de server | aan | [cht-27-de-schakelaar-van-het-teambord-op-de-server.md](functionaliteiten/cht-27-de-schakelaar-van-het-teambord-op-de-server.md) |

De beginwaarde van een vlag komt uit de migratie. `CLAUDE.md:3551` zegt dat het teambord op 6 december 2026 voor het hele team aan is
gezet; dat is `[alleen documentatie]`, de stand in productie is niet onderzocht.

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
