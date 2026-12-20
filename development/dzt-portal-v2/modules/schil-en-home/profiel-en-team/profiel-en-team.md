# Module: Profiel en team

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module bundelt vijf onderdelen rond de mensen van het team. Profiel en Team: ieder vult zijn eigen profiel met foto in en ziet dat van collega's (portaal, `#profiel` en `#team`). Je dag en de watchtower: een dagplan per rol met nieuws en een doel van de week; voor de eigenaar en begeleiders een kaart per persoon (routes `/api/jedag` en `/api/team`; het scherm staat in Command). Het kantoorscherm: een dashboard met prio-tickets, alarm en de agenda van het team (`/dashboard`), met daarbij wie er op kantoor is (`/board`). Wie is waar: een kaart per collega met waar hij is en of hij aan het werk is (portaal, `#wieiswaar`), gevoed door de agenda, de eigen stand en een sein van buiten. Punten en seizoen: een ranglijst per kwartaal (Werk, `#seizoen`) met een wekelijkse pushmelding.

## Afbakening en bestanden

Erbij: het profiel met de foto en de avatar; de lijst Team; Je dag (dagplan, afvinken, klanten van de week, nieuws, doel van de week) en de watchtower; het dashboard en de rol `kantoorscherm`; de stand uit de agenda, de eigen stand voor vandaag en het board; Wie is waar met het sein van een bron en het beheerscript; het seizoen met de puntentelling, de beloning, de moeilijkheid van een ticket en de wekelijkse melding.

Niet erbij (zie [koppelingen](koppelingen.md)): Home en de kaart Meldingen op dit toestel (module `home`); de schil en het menu (module `schil`); het teambord en de chat (module `chat-en-teambord`); het dagplan van de stagiair en de opslag in het schema `learning` (module `learning`); tickets, het open werk en het scherm van Werk (modules `service` en `werk-scherm`); Command als geheel (module `command`); Vraag DZT (modules `kantoor-motor` en `assistent-en-gesprek`); de vertrekmelding en de agenda (module `vandaag-en-dag`); het wifi-seintje van de eigenaar (module `werknemers-en-locatie`); verlof (module `verlof`); de push zelf (module `achtergrond-en-ai`) en het aanzetten per toestel (module `uren`); de check-in van de week (module `kantoor-hulp`); de sloten per host en rol als geheel (modules `server` en `identiteit`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `profiel/routes.mjs` | De acht routes van profiel en foto, de keuring van de velden en van het fototype | 98 |
| `team/jedag.mjs` | Je dag, het werkplan, de klanten van de week, nieuws, het doel van de week en de watchtower | 271 |
| `kantoorscherm/routes.mjs` | Het dashboard (tickets, agenda, reistijd), `leesTeamVandaag` en de eigen stand | 150 |
| `kantoorscherm/aanwezig.mjs` | De stand per collega uit de agenda (`standVan`), werktijd en de strook | 92 |
| `kantoorscherm/scherm.html`, `kantoorscherm/scherm.js` | De pagina `/dashboard` | 67, 127 |
| `kantoorscherm/board.html`, `kantoorscherm/board.js` | De pagina `/board` | 25, 40 |
| `wieiswaar/routes.mjs` | De kaart per collega, de route en het sein van een bron | 159 |
| `wieiswaar/beheer.mjs` | Het beheerscript voor bronnen en de kantoorwifi per collega | 31 |
| `seizoen/routes.mjs` | De stand, de beloning, de moeilijkheid en de ronde met het model | 105 |
| `seizoen/push.mjs` | De wekelijkse melding | 62 |
| `profiel/toets.mjs`, `seizoen/toets.mjs`, `wieiswaar/toets.mjs`, `kantoorscherm/toets.mjs` | De toetsen van de module | 110, 145, 168, 223 |
| `server.mjs` | Koppelen van de routes, de paden per host, het slot van de rol `kantoorscherm`, het sein voor de identiteit, de twee taken | 2411 (deel) |
| `hulp.mjs` | `BUITEN_KRING`, `inKring`, `KRING_SQL` | 87 (deel) |
| `portaal/portaal.js` | De schermen `#profiel`, `#profiel/<id>`, `#team`, `#wieiswaar`, de kaart van de eigen stand, het nieuws en het seizoen op Home | 2827 (deel) |
| `app.js` | De schermen `#jedag` en `#team` van Command, de kaart van het seizoen, het doorsturen naar het portaal | 10624 (deel) |
| `werk/scherm.js` | Het scherm `#seizoen`, de regel op Mijn werk en het veld Moeilijkheid | 5067 (deel) |
| `dzt-schil.js` | `window.dztAvatar`, het menu onder de avatar, de menuregels Team en Wie is waar | 1428 (deel) |
| `migraties/1015-nieuws-doel.sql` | `learning.nieuws`, `learning.nieuws_gelezen`, `learning.doel`, het recht `nieuws.schrijven` | 62 |
| `migraties/1086-seizoen.sql` | `seizoen`, de view `seizoen_punt`, kolommen en trigger op `werkitem` | 64 |
| `migraties/1087-seizoen-push.sql` | `seizoen_push`, `push_toestel.seizoen`, twee flags | 22 |
| `migraties/1110-seizoen-learning.sql` | De view met lagere punten voor Learning | 36 |
| `migraties/1115-profiel.sql` | `profiel` | 19 |
| `migraties/1196-kantoorscherm.sql` | De rol `kantoorscherm` in de CHECK op `gebruiker.rol` | 6 |
| `migraties/1223-checkin.sql` | De laatste versie van de view `seizoen_punt` (met de check-in) | 61 |
| `migraties/1327-aanwezig-zelf.sql` | `aanwezig_zelf` | 14 |
| `migraties/1480-wie-is-waar.sql` | `wieiswaar_stand`, `wieiswaar_bron` | 24 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:121-160` (imports), `server.mjs:250` en `server.mjs:267-268` (paden per host), `server.mjs:324-328` (rollen en de routes van de stagiair), `server.mjs:362-366` en `server.mjs:1571-1576` (de rol `kantoorscherm`), `server.mjs:640-642`, `server.mjs:675`, `server.mjs:939`, `server.mjs:1019`, `server.mjs:1025-1026`, `server.mjs:1030` (koppelen van de routes), `server.mjs:1086` en `server.mjs:1432-1438` (het sein), `server.mjs:1116` (`ZONDER_BON`), `server.mjs:1232-1234` (de pagina's), `server.mjs:1940-1943` en `server.mjs:2122-2126` (de taken). `app.js:117-143`, `app.js:240`, `app.js:389-390`, `app.js:1305-1570`, `app.js:3795`, `app.js:3814-3823`. `portaal/portaal.js:12`, `portaal/portaal.js:455-464`, `portaal/portaal.js:1136-1149`, `portaal/portaal.js:1196-1230`, `portaal/portaal.js:1283-1498`, `portaal/portaal.js:2778-2787`. `werk/scherm.js:421`, `werk/scherm.js:4801-4856`, `werk/scherm.js:4949-4950`. `dzt-schil.js:590-602`, `dzt-schil.js:661`, `dzt-schil.js:684`, `dzt-schil.js:715-716`, `dzt-schil.js:950-962`, `dzt-schil.js:983-1016`.

Gelezen, helemaal: `profiel/routes.mjs`, `team/jedag.mjs`, de zes bestanden in `kantoorscherm/` behalve `toets.mjs`, `wieiswaar/routes.mjs`, `wieiswaar/beheer.mjs`, `seizoen/routes.mjs`, `seizoen/push.mjs`, de migraties 1086, 1087, 1110, 1115, 1196, 1223, 1327 en 1480.

Gelezen, deels: de regels van `server.mjs`, `app.js`, `portaal/portaal.js`, `werk/scherm.js` en `dzt-schil.js` die hierboven staan; `hulp.mjs:8-15`; `migraties/1015-nieuws-doel.sql:1-12`, `:20-24`, `:30-38` en de regels die zoeken op de tabelnamen opleverde; `migraties/995-dagplan.sql:4-10`; `migraties/1105-inbox-breed.sql:60-72`; `migraties/1020-werk.sql:35`; `urenapp/routes.mjs:432-446`; `portaal/portaal.js:1232-1279` (alleen de regels met `urenpush` en `soort`); de vier toetsbestanden van de module en `learning/toets.mjs:1091-1195` (de kopregels van de blokken en enkele beweringen, niet elke bewering); `CLAUDE.md:2742-2755`, `CLAUDE.md:3115-3131`, `CLAUDE.md:3825-3845`, `CLAUDE.md:3862`; `docs/handboek/moduleoverzicht.md:50`.

Niet gelezen: `werk/signalen.mjs`, `werk/lezers.mjs`, `werk/kern.mjs`, `learning/dagplan.mjs`, `learning/stof.mjs`, `leren/motor.mjs`, `dag/routes.mjs`, `dag/kern.mjs`, `dag/voorbereiding.mjs`, `vandaag/dag.mjs`, `uren.mjs`, `agenda.mjs`, `mail/planblok.mjs`, `mail/weging.mjs`, `locatie/kern.mjs`, `verlof/routes.mjs`, `teambord/routes.mjs`, `kantoor/vraag.mjs`, `hr/cijfers.mjs`, `push.mjs`, `fit/routes.mjs` (andere modules, alleen als koppeling genoemd); `migraties/1137-stagepool.sql` en `migraties/1151-projectstap-enige-taak.sql` (oudere versies van de view); de plannen in `plannen/` en de root-`CLAUDE.md` waar de code naar verwijst (die staan buiten de repo).

## Wie mag wat

Welke rechten een rol in productie heeft is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigen kring: ingelogd, geen agent, rol niet `agent`, `finance`, `partner`, `marketing`, `klant` of `kantoorscherm` | Profielen lezen, het eigen profiel en de eigen foto wijzigen, de foto's zien; het seizoen lezen; de eigen stand zetten; Wie is waar lezen. Ieder ander krijgt 404 | `hulp.mjs:13-15`, `profiel/routes.mjs:39`, `seizoen/routes.mjs:53`, `kantoorscherm/routes.mjs:133`, `kantoorscherm/routes.mjs:139`, `wieiswaar/routes.mjs:103` |
| Iedere ingelogde gebruiker behalve de agent | Je dag lezen, nieuws als gelezen markeren, het eigen doel zetten | `team/jedag.mjs:130`, `team/jedag.mjs:183`, `team/jedag.mjs:192` |
| De eigenaar (e-mail gelijk aan `EIGENAAR`) | De foto van een ander weghalen; de beloning kiezen; de moeilijkheid aanpassen; nieuws plaatsen; een doel zetten voor ieder ander; de watchtower over iedereen; de reistijd op het dashboard. Geen eigen plan, doel of afvinken op Je dag; in het seizoen zonder plaats | `profiel/routes.mjs:45`, `seizoen/routes.mjs:65`, `seizoen/routes.mjs:72`, `team/jedag.mjs:207`, `team/jedag.mjs:132`, `team/jedag.mjs:184-187`, `team/jedag.mjs:240`, `team/jedag.mjs:247`, `kantoorscherm/routes.mjs:106`, `seizoen/routes.mjs:46` |
| De rol `techlead` | De triage in zijn dagplan; de moeilijkheid aanpassen | `team/jedag.mjs:126`, `seizoen/routes.mjs:59`, `seizoen/routes.mjs:72` |
| Het recht `nieuws.schrijven` (in de migratie: `techlead`) | Nieuws plaatsen | `team/jedag.mjs:207`, `migraties/1015-nieuws-doel.sql:54` |
| Een begeleider (staat als `begeleider_id` in `learning.profiel`) | De watchtower over zijn eigen mensen; een doel voor hen zetten | `team/jedag.mjs:132-133`, `team/jedag.mjs:173`, `team/jedag.mjs:231` |
| Het recht `werk.gebruiken`, in de kring en geen stagiair | Het dashboard en de lijst van het team op het board | `kantoorscherm/routes.mjs:60`, `kantoorscherm/routes.mjs:136` |
| De rol `stagiair` | Geen plan op Je dag (dat staat in Learning); op Wie is waar van een ander geen klantnaam en geen titels; geen dashboard. Op `app.dztechnologies.dev` van deze module alleen `GET /api/jedag` en `GET` en `POST /api/seizoen` | `team/jedag.mjs:117`, `wieiswaar/routes.mjs:114-116`, `kantoorscherm/routes.mjs:60`, `server.mjs:327-328`, `server.mjs:1589` |
| De rol `kantoorscherm` | Alleen `GET /api/dashboard` en de pagina `/dashboard`, op elk adres; zonder klantnamen | `server.mjs:364-366`, `server.mjs:1571-1576`, `kantoorscherm/routes.mjs:113`, `kantoorscherm/routes.mjs:123` |
| Een bron met een sleutel in `X-DZT-Bron` | Per account op kantoor of via VPN aan of uit zetten | `server.mjs:1434`, `wieiswaar/routes.mjs:139-157` |
| De host `portal.dztechnologies.dev` | De paden `seizoen`, `jedag`, `profiel`, `profielen`, `profielfoto`, `dashboard`, `aanwezigheid` en `wieiswaar` en de pagina's `/dashboard` en `/board` staan in de lijst van het portaal | `server.mjs:267-268` |
| De hosts van Werk | Van deze module staat `seizoen` in `WERK_PAD` | `server.mjs:250` |
| De host van de Uren-app | Geen pad van deze module in `UREN_PAD` | `server.mjs:239` |

## Functionaliteiten

Dertig functionaliteiten, in één map. De groepen: profiel en Team (PRF-01 tot en met PRF-06), Je dag en de watchtower (PRF-07 tot en met PRF-14), het kantoorscherm en wie er op kantoor is (PRF-15 tot en met PRF-21), Wie is waar (PRF-22 tot en met PRF-24), punten en seizoen (PRF-25 tot en met PRF-30).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRF-01 | Het eigen profiel lezen en wijzigen | aan | [prf-01-het-eigen-profiel-lezen-en-wijzigen.md](functionaliteiten/prf-01-het-eigen-profiel-lezen-en-wijzigen.md) |
| PRF-02 | Een profielfoto zetten of weghalen | aan | [prf-02-een-profielfoto-zetten-of-weghalen.md](functionaliteiten/prf-02-een-profielfoto-zetten-of-weghalen.md) |
| PRF-03 | Het profiel van een collega bekijken | aan | [prf-03-het-profiel-van-een-collega-bekijken.md](functionaliteiten/prf-03-het-profiel-van-een-collega-bekijken.md) |
| PRF-04 | De eigenaar haalt de foto van een collega weg | aan | [prf-04-de-eigenaar-haalt-de-foto-van-een-collega-weg.md](functionaliteiten/prf-04-de-eigenaar-haalt-de-foto-van-een-collega-weg.md) |
| PRF-05 | Team: de lijst van collega's met hun profiel | aan | [prf-05-team-de-lijst-van-collegas-met-hun-profiel.md](functionaliteiten/prf-05-team-de-lijst-van-collegas-met-hun-profiel.md) |
| PRF-06 | De profielfoto serveren en de avatar in elke schil | aan | [prf-06-de-profielfoto-serveren-en-de-avatar-in-elke-schil.md](functionaliteiten/prf-06-de-profielfoto-serveren-en-de-avatar-in-elke-schil.md) |
| PRF-07 | Je dag lezen: het dagplan per rol | route aan; scherm doorgestuurd | [prf-07-je-dag-lezen-het-dagplan-per-rol.md](functionaliteiten/prf-07-je-dag-lezen-het-dagplan-per-rol.md) |
| PRF-08 | Een ticket van het dagplan afvinken | route aan; scherm doorgestuurd | [prf-08-een-ticket-van-het-dagplan-afvinken.md](functionaliteiten/prf-08-een-ticket-van-het-dagplan-afvinken.md) |
| PRF-09 | Klanten van de week | route aan; scherm doorgestuurd | [prf-09-klanten-van-de-week.md](functionaliteiten/prf-09-klanten-van-de-week.md) |
| PRF-10 | Nieuws lezen en als gelezen markeren | aan | [prf-10-nieuws-lezen-en-als-gelezen-markeren.md](functionaliteiten/prf-10-nieuws-lezen-en-als-gelezen-markeren.md) |
| PRF-11 | Nieuws plaatsen | route aan; scherm doorgestuurd | [prf-11-nieuws-plaatsen.md](functionaliteiten/prf-11-nieuws-plaatsen.md) |
| PRF-12 | Het doel van de week zetten en afvinken | route aan; scherm doorgestuurd | [prf-12-het-doel-van-de-week-zetten-en-afvinken.md](functionaliteiten/prf-12-het-doel-van-de-week-zetten-en-afvinken.md) |
| PRF-13 | Team (watchtower): een kaart per persoon | route aan; scherm doorgestuurd | [prf-13-team-watchtower-een-kaart-per-persoon.md](functionaliteiten/prf-13-team-watchtower-een-kaart-per-persoon.md) |
| PRF-14 | Het scherm Je dag in Command | doorgestuurd | [prf-14-het-scherm-je-dag-in-command.md](functionaliteiten/prf-14-het-scherm-je-dag-in-command.md) |
| PRF-15 | Dashboard: prio-tickets met alarm | aan; geen link naar het scherm gevonden | [prf-15-dashboard-prio-tickets-met-alarm.md](functionaliteiten/prf-15-dashboard-prio-tickets-met-alarm.md) |
| PRF-16 | Dashboard: de agenda van het team vandaag | aan | [prf-16-dashboard-de-agenda-van-het-team-vandaag.md](functionaliteiten/prf-16-dashboard-de-agenda-van-het-team-vandaag.md) |
| PRF-17 | Dashboard: reistijd voor de eigenaar | aan | [prf-17-dashboard-reistijd-voor-de-eigenaar.md](functionaliteiten/prf-17-dashboard-reistijd-voor-de-eigenaar.md) |
| PRF-18 | Het schermaccount: de rol kantoorscherm en zijn slot | aan | [prf-18-het-schermaccount-de-rol-kantoorscherm-en-zijn-slot.md](functionaliteiten/prf-18-het-schermaccount-de-rol-kantoorscherm-en-zijn-slot.md) |
| PRF-19 | Wie is er op kantoor: de stand uit de agenda | aan | [prf-19-wie-is-er-op-kantoor-de-stand-uit-de-agenda.md](functionaliteiten/prf-19-wie-is-er-op-kantoor-de-stand-uit-de-agenda.md) |
| PRF-20 | De eigen stand voor vandaag zetten | aan | [prf-20-de-eigen-stand-voor-vandaag-zetten.md](functionaliteiten/prf-20-de-eigen-stand-voor-vandaag-zetten.md) |
| PRF-21 | Het board: wie is er | aan | [prf-21-het-board-wie-is-er.md](functionaliteiten/prf-21-het-board-wie-is-er.md) |
| PRF-22 | Wie is waar: een kaart per collega | aan | [prf-22-wie-is-waar-een-kaart-per-collega.md](functionaliteiten/prf-22-wie-is-waar-een-kaart-per-collega.md) |
| PRF-23 | Het sein van een bron: op kantoor of via VPN | aan; kantoor per persoon achter `wieiswaar.wifi:<id>` | [prf-23-het-sein-van-een-bron-op-kantoor-of-via-vpn.md](functionaliteiten/prf-23-het-sein-van-een-bron-op-kantoor-of-via-vpn.md) |
| PRF-24 | Bronnen en de kantoorwifi per collega beheren (script) | aan (script) | [prf-24-bronnen-en-de-kantoorwifi-per-collega-beheren.md](functionaliteiten/prf-24-bronnen-en-de-kantoorwifi-per-collega-beheren.md) |
| PRF-25 | De stand van het seizoen: de ranglijst | aan | [prf-25-de-stand-van-het-seizoen-de-ranglijst.md](functionaliteiten/prf-25-de-stand-van-het-seizoen-de-ranglijst.md) |
| PRF-26 | De puntentelling: de view seizoen_punt | aan | [prf-26-de-puntentelling-de-view-seizoen-punt.md](functionaliteiten/prf-26-de-puntentelling-de-view-seizoen-punt.md) |
| PRF-27 | De beloning van het seizoen kiezen | aan | [prf-27-de-beloning-van-het-seizoen-kiezen.md](functionaliteiten/prf-27-de-beloning-van-het-seizoen-kiezen.md) |
| PRF-28 | De moeilijkheid van een ticket aanpassen | aan | [prf-28-de-moeilijkheid-van-een-ticket-aanpassen.md](functionaliteiten/prf-28-de-moeilijkheid-van-een-ticket-aanpassen.md) |
| PRF-29 | De moeilijkheid schatten door het model | aan; geen flag gevonden | [prf-29-de-moeilijkheid-schatten-door-het-model.md](functionaliteiten/prf-29-de-moeilijkheid-schatten-door-het-model.md) |
| PRF-30 | De wekelijkse seizoensmelding per push | schaduw: flag `seizoen.push` (false), `seizoen.push.schaduw` (true) | [prf-30-de-wekelijkse-seizoensmelding-per-push.md](functionaliteiten/prf-30-de-wekelijkse-seizoensmelding-per-push.md) |

Routes per functionaliteit: `GET /api/profiel` (PRF-01, PRF-06), `PUT /api/profiel` (PRF-01), `POST /api/profielfoto` en `DELETE /api/profielfoto` (PRF-02), `GET /api/profiel/:id` (PRF-03), `DELETE /api/profielfoto/:id` (PRF-04), `GET /api/profielen` (PRF-05), `GET /api/profielfoto/:id` (PRF-06), `GET /api/jedag` (PRF-07, PRF-09, PRF-10, PRF-12), `POST /api/jedag` (PRF-08, PRF-10, PRF-11, PRF-12), `GET /api/team` (PRF-13), `GET /api/dashboard` (PRF-15, PRF-16, PRF-17, PRF-19), `GET /api/aanwezigheid` (PRF-20, PRF-21), `POST /api/aanwezigheid` (PRF-20), `GET /api/wieiswaar` (PRF-22), `POST /api/wieiswaar/sein` (PRF-23, in `server.mjs`), `GET /api/seizoen` (PRF-25), `POST /api/seizoen` (PRF-27, PRF-28).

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
