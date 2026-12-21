# Module: Werk-scherm

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Werk-scherm is de pagina van Werk als geheel: de schil waarin Service, Projecten en een aantal schermen van andere modules staan. Het is één
HTML-pagina (`werk/werk.html`) met één klassiek script (`werk/scherm.js`) dat het menu tekent, de hash in de adresbalk vertaalt naar een scherm
en alle verzoeken naar de server doet. Daaronder ligt offline werken: een kopie per project in IndexedDB met een wachtrij voor vijf soorten
wijzigingen (`werk/offline.js`) en een servicewerker die de schil zonder verbinding opent (`werk/sw.js`). De schil staat op
`service.dztechnologies.dev` en `projecten.dztechnologies.dev` als voorpagina en onder `/werk` op elk ander adres (`server.mjs:247-251`,
`server.mjs:1220-1223`, `server.mjs:1584`).

## Afbakening en bestanden

Erbij: de pagina en haar opbouw, het menu (tabbalk, lade, zijbalk), de router, de foutmeldingen bij laden, Hulp, Terug en Naar Command, de
api-laag van het scherm, de veilige weergave van Markdown, de gedeelde bouwstenen van het scherm, Delen naar DZT vanaf Android (de ontvangst),
offline werken (kopie, wachtrij, botsingen, Wacht op verbinding, verversen) en de servicewerker. Daarnaast, kort, de schermen in
`werk/scherm.js` die niet bij Service of Projecten horen en nog door geen andere module uit dit bestand zijn beschreven (WSC-25 tot en met WSC-30).

Niet erbij (zie [koppelingen](koppelingen.md)): de schermen van Service (Mijn werk, Tickets, het ticket, Dev, Wie doet wat, Zoeken, Cijfers,
Beheer, de timerkaart) en van Projecten (het bord, de projectpagina, Bespreken, de overdracht); de routes `/api/...` zelf; `dzt-schil.js`
(de bouwstenen `h`, `vul`, `toast`, `dztOffline`, `dztDeel`); `inbox.js`; het Seizoen, Beveiliging, de tab Reiskosten en het declaratieblad
(die zijn al beschreven door hun modules).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `werk/scherm.js` | Het script van de schil: iconen, api, offlinebalk, Wacht op verbinding, Markdown, bouwstenen, alle schermen, menu, router en start | 5067 (deel: het raamwerk en de overige schermen) |
| `werk/offline.js` | `OFFLINE`: de pure logica (getoetst zonder browser) en de opslag in IndexedDB, de wachtrij en het verversen | 448 |
| `werk/sw.js` | De servicewerker van de schil (`/werk-sw.js`) | 59 |
| `werk/werk.html` | De pagina met de eigen CSS van Werk en de volgorde van de scripts | 425 |
| `werk/toets-offline.mjs` | De toets van offline werken en van een paar regels in `scherm.js`, `sw.js`, `werk.html` en het manifest | 240 |
| `server.mjs` | `SUPPORT`, `PROJECTEN`, `WERK_PAD`, `WERK_SCHIL`, `PARTNER_STATISCH`, `STATISCH` voor `/werk`, de voorpagina per host, het manifest per host, `portaal_offline` in `/api/ik`, `x-dzt-als` en `x-dzt-geschreven` in `muteer` | 2411 (deel) |
| `werk/werk.webmanifest` | Het manifest (installeren, Delen); bij de indeling toegewezen aan Service | 21 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:243-251` (hosts en paden), `server.mjs:345` (partner),
`server.mjs:662-664` (`portaal_offline`), `server.mjs:1121-1123` en `server.mjs:1142-1145` (koppen van de wachtrij), `server.mjs:1219-1223`
(statische bestanden), `server.mjs:1337-1339` (host-slot), `server.mjs:1555` en `server.mjs:1584` (voorpagina), `server.mjs:1597-1602`
(manifest per host). In `dzt-schil.js`: `dztOffline.opSlot` (`dzt-schil.js:357`), `dztOffline.wachtrijen` (`dzt-schil.js:410-414`), de
huidige module in het portaalmenu (`dzt-schil.js:699`).

Gelezen, helemaal: `werk/offline.js`, `werk/sw.js`, `werk/werk.html`, `werk/werk.webmanifest`, `werk/toets-offline.mjs` (de blokken 118-240
regel voor regel, 1-117 op de kopregels), `migraties/1194-portaal-offline.sql`.

Gelezen, deels: `werk/scherm.js` (1-344, 686-760, 923-960, 998-1012, 1716-1775, 2297-2350, 2579-2600, 2689-2693, 2943-2958, 3028-3032,
3663-3760, 4455-4462, 4564-4600, 4693-4800, 4945-5067; van de rest de koppen en de aanroepen van `api(`); `server.mjs` (240-262, 336-350,
662-664, 1114-1150, 1212-1232, 1330-1350, 1545-1612); `dzt-schil.js` (225-240, 355-362, 405-420, 690-705); `werk/toets.mjs` (948-985);
`scripts/uren.mjs` (13, 54-71); `CLAUDE.md` (2216-2403); `docs/werk-fase1-dennie.md` (1-30); `package.json` (18).

Niet gelezen: de schermen van Service en Projecten in `werk/scherm.js` (beschreven door die modules); de routes achter `WERK_PAD`;
`inbox.js`; `opslot.js`; `schilwerker.js`; `portaal/sw.js`; de plannen in `plannen/` (buiten de repo).

## Wie mag wat

Werk-scherm heeft geen eigen rechten in de database. Het scherm leest de rechten uit `GET /api/ik` en verbergt wat iemand niet mag; de routes
zelf beslissen. Welke rechten een rol in productie heeft, is `[onbekend]`.

| Rol of recht | Wat mag hij in de schil | Vindplaats |
|---|---|---|
| Iedere ingelogde gebruiker | De schil openen; Mijn werk, Zoeken, Klanten, Chat, Seizoen, Cijfers, Wacht op verbinding en het ticketdetail als scherm; Hulp | `werk/scherm.js:4992-4995`, `werk/scherm.js:4952` |
| `werk.gebruiken` (in het scherm `alles`) | De menuknoppen Projecten, Tickets, Wie doet wat en Dev; de schermen Projecten, project, documentatie, Bespreken, Tickets, Wie doet wat, Dev en Gedeeld; de extra regels in Hulp; de startpagina Projecten op `projecten.` | `werk/scherm.js:5031`, `werk/scherm.js:5034`, `werk/scherm.js:4994-4995`, `werk/scherm.js:4783-4786` |
| `werk.beheren` (in het scherm `beheer`) | De menuknop Beheer; de schermen Beheer en de overdracht | `werk/scherm.js:5032`, `werk/scherm.js:5036`, `werk/scherm.js:4995` |
| De rol partner | Alleen Projecten: elke andere hash wordt het bord; alleen de knop Projecten in het menu; geen Beveiliging. Op de server alleen de statische bestanden in `PARTNER_STATISCH`; `/` is de Werk-schil | `werk/scherm.js:4993`, `werk/scherm.js:5033-5035`, `werk/scherm.js:4995`, `server.mjs:345`, `server.mjs:1553-1557` |
| `werk.gebruiken` of `werk.eigen` met `portaal_offline` | De wachtrij van Werk gaat ook weg vanuit een andere module op hetzelfde adres | `dzt-schil.js:410-414` |
| `portaal_offline` in `/api/ik` (vlaggen `portaal.offline` en de eigenaar, `portaal.offline.team` of `portaal.offline.account:<id>`) | Mijn werk wordt bij elke GET op het toestel bewaard | `server.mjs:664`, `werk/scherm.js:5040`, `werk/offline.js:39-40` |
| `ik.command` | De link Naar Command op een eigen adres (`learning.`, `uren.`, `service.`, `projecten.`, `sales.`, `portal.`); op `app.` altijd | `werk/scherm.js:57-60` |
| De eigenaar | Delen naar DZT (de route `POST /api/gedeeld` geeft anderen 404; het scherm meldt dat) | `werk/scherm.js:4970-4971`, `werk/scherm.js:4982` |
| De hosts `service.` en `projecten.` | Alleen de paden in `WERK_PAD` en `WERK_SCHIL` en `/`; de rest geeft 404 | `server.mjs:250-251`, `server.mjs:1338-1339` |

## Functionaliteiten

Eén bestand per functionaliteit, in drie groepen: `functionaliteiten/raamwerk/` (de schil zelf), `functionaliteiten/offline/` (offline werken en
de servicewerker) en `functionaliteiten/andere-schermen/` (schermen in `werk/scherm.js` die bij een andere module horen en daar nog niet zijn
beschreven).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| WSC-01 | De Werk-schil op elk adres | aan; de routes erachter achter de flag `werk` | [wsc-01-de-werk-schil-op-elk-adres.md](functionaliteiten/raamwerk/wsc-01-de-werk-schil-op-elk-adres.md) |
| WSC-02 | Starten: account, rechten en naam | aan | [wsc-02-starten-account-rechten-en-naam.md](functionaliteiten/raamwerk/wsc-02-starten-account-rechten-en-naam.md) |
| WSC-03 | Het menu: tabbalk, lade en zijbalk | aan | [wsc-03-het-menu-tabbalk-lade-en-zijbalk.md](functionaliteiten/raamwerk/wsc-03-het-menu-tabbalk-lade-en-zijbalk.md) |
| WSC-04 | Van adres naar scherm: de router | aan | [wsc-04-van-adres-naar-scherm-de-router.md](functionaliteiten/raamwerk/wsc-04-van-adres-naar-scherm-de-router.md) |
| WSC-05 | Meldingen als een scherm niet laadt | aan | [wsc-05-meldingen-als-een-scherm-niet-laadt.md](functionaliteiten/raamwerk/wsc-05-meldingen-als-een-scherm-niet-laadt.md) |
| WSC-06 | Terug, Volgende en Naar Command | aan | [wsc-06-terug-volgende-en-naar-command.md](functionaliteiten/raamwerk/wsc-06-terug-volgende-en-naar-command.md) |
| WSC-07 | Hulp en uitleg | aan | [wsc-07-hulp-en-uitleg.md](functionaliteiten/raamwerk/wsc-07-hulp-en-uitleg.md) |
| WSC-08 | Het blad en de lade sluiten, naar de inhoud | aan | [wsc-08-het-blad-en-de-lade-sluiten-naar-de-inhoud.md](functionaliteiten/raamwerk/wsc-08-het-blad-en-de-lade-sluiten-naar-de-inhoud.md) |
| WSC-09 | Een link delen met een collega | aan | [wsc-09-een-link-delen-met-een-collega.md](functionaliteiten/raamwerk/wsc-09-een-link-delen-met-een-collega.md) |
| WSC-10 | Delen naar DZT vanaf Android | aan; alleen de eigenaar | [wsc-10-delen-naar-dzt-vanaf-android.md](functionaliteiten/raamwerk/wsc-10-delen-naar-dzt-vanaf-android.md) |
| WSC-11 | De api van het scherm: time-out, sleutel en aanmelding | aan | [wsc-11-de-api-van-het-scherm.md](functionaliteiten/raamwerk/wsc-11-de-api-van-het-scherm.md) |
| WSC-12 | Markdown veilig tonen | aan | [wsc-12-markdown-veilig-tonen.md](functionaliteiten/raamwerk/wsc-12-markdown-veilig-tonen.md) |
| WSC-13 | Gedeelde bouwstenen van het scherm | aan | [wsc-13-gedeelde-bouwstenen-van-het-scherm.md](functionaliteiten/raamwerk/wsc-13-gedeelde-bouwstenen-van-het-scherm.md) |
| WSC-14 | Installeren op het beginscherm | aan | [wsc-14-installeren-op-het-beginscherm.md](functionaliteiten/raamwerk/wsc-14-installeren-op-het-beginscherm.md) |
| WSC-15 | Een project offline beschikbaar maken, vernieuwen of weghalen | aan; geen flag | [wsc-15-een-project-offline-beschikbaar-maken.md](functionaliteiten/offline/wsc-15-een-project-offline-beschikbaar-maken.md) |
| WSC-16 | Lezen zonder verbinding: de kopie | aan | [wsc-16-lezen-zonder-verbinding-de-kopie.md](functionaliteiten/offline/wsc-16-lezen-zonder-verbinding-de-kopie.md) |
| WSC-17 | Mijn werk op het toestel | flag `portaal.offline` (false) | [wsc-17-mijn-werk-op-het-toestel.md](functionaliteiten/offline/wsc-17-mijn-werk-op-het-toestel.md) |
| WSC-18 | Schrijven zonder verbinding: de wachtrij | aan; geen flag | [wsc-18-schrijven-zonder-verbinding-de-wachtrij.md](functionaliteiten/offline/wsc-18-schrijven-zonder-verbinding-de-wachtrij.md) |
| WSC-19 | De wachtrij versturen | aan | [wsc-19-de-wachtrij-versturen.md](functionaliteiten/offline/wsc-19-de-wachtrij-versturen.md) |
| WSC-20 | Een botsing in de documentatie: Mijn versie of Hun versie | aan | [wsc-20-een-botsing-in-de-documentatie.md](functionaliteiten/offline/wsc-20-een-botsing-in-de-documentatie.md) |
| WSC-21 | Wacht op verbinding en de offlinebalk | aan | [wsc-21-wacht-op-verbinding-en-de-offlinebalk.md](functionaliteiten/offline/wsc-21-wacht-op-verbinding-en-de-offlinebalk.md) |
| WSC-22 | Verversen en opruimen van wat op het toestel staat | aan | [wsc-22-verversen-en-opruimen.md](functionaliteiten/offline/wsc-22-verversen-en-opruimen.md) |
| WSC-23 | Een ander account of een account op slot op het toestel | aan | [wsc-23-een-ander-account-of-een-account-op-slot.md](functionaliteiten/offline/wsc-23-een-ander-account-of-een-account-op-slot.md) |
| WSC-24 | De servicewerker: de schil zonder verbinding | aan | [wsc-24-de-servicewerker.md](functionaliteiten/offline/wsc-24-de-servicewerker.md) |
| WSC-25 | Klanten: de lijst en de klantkaart voor het team | aan | [wsc-25-klanten-de-lijst-en-de-klantkaart.md](functionaliteiten/andere-schermen/wsc-25-klanten-de-lijst-en-de-klantkaart.md) |
| WSC-26 | Gedeeld uit WhatsApp | aan; alleen de eigenaar | [wsc-26-gedeeld-uit-whatsapp.md](functionaliteiten/andere-schermen/wsc-26-gedeeld-uit-whatsapp.md) |
| WSC-27 | Chat | aan | [wsc-27-chat.md](functionaliteiten/andere-schermen/wsc-27-chat.md) |
| WSC-28 | Scherm delen en meekijken | aan | [wsc-28-scherm-delen-en-meekijken.md](functionaliteiten/andere-schermen/wsc-28-scherm-delen-en-meekijken.md) |
| WSC-29 | Documentatie per project | aan; lagen achter een schakelaar `[onbekend]` | [wsc-29-documentatie-per-project.md](functionaliteiten/andere-schermen/wsc-29-documentatie-per-project.md) |
| WSC-30 | Inkoop, Voortgang en Scope op de projectpagina | aan | [wsc-30-inkoop-voortgang-en-scope-op-de-projectpagina.md](functionaliteiten/andere-schermen/wsc-30-inkoop-voortgang-en-scope-op-de-projectpagina.md) |

### Schermen in de schil en hun module

| Hash | Scherm | Module | Vindplaats |
|---|---|---|---|
| `#mijn`, leeg | Mijn werk | service | `werk/scherm.js:405`, `werk/scherm.js:4994` |
| `#open` | Tickets | service | `werk/scherm.js:458` |
| `#zoek` | Zoeken | service | `werk/scherm.js:638` |
| `#<SLEUTEL>`, `#id/<n>` | Het ticket | service | `werk/scherm.js:998`, `werk/scherm.js:5006` |
| `#dev` | Het Dev-bord | service | `werk/scherm.js:3234` |
| `#wie`, `#wie/zonder`, `#wie/zonder/over` | Wie doet wat | service | `werk/scherm.js:3280` |
| `#cijfers` | Cijfers | service | `werk/scherm.js:4863` |
| `#beheer` | Beheer | service | `werk/scherm.js:4877` |
| `#projecten` | Het projectenbord | projecten | `werk/scherm.js:1939` |
| `#project/<id>`, `#project/<id>/<taak>` | De projectpagina | projecten | `werk/scherm.js:2109` |
| `#bespreken/<id>` | Bespreken met de klant | projecten | `werk/scherm.js:3469` |
| `#overdracht` | De overdracht | projecten | `werk/scherm.js:3417` |
| `#project/<id>/reiskosten` | De tab Reiskosten | ritten-en-reiskosten | `werk/scherm.js:3831` |
| `#project/<id>/scope` | Scope en levering | project-uitvoering (hier WSC-30) | `werk/scherm.js:3747` |
| `#doc/<id>` en de onderpaden | Documentatie per project | project-documenten (hier WSC-29) | `werk/scherm.js:2342`, `werk/scherm.js:5005` |
| `#klanten`, `#klant/<id>` | Klanten en de klantkaart | klanten (hier WSC-25) | `werk/scherm.js:689`, `werk/scherm.js:735` |
| `#gedeeld` | Gedeeld uit WhatsApp | gedeeld-uit-whatsapp (hier WSC-26) | `werk/scherm.js:937` |
| `#chat`, `#chat/<id>` | Chat | chat-en-teambord (hier WSC-27, WSC-28) | `werk/scherm.js:4564`, `werk/scherm.js:4578` |
| `#seizoen` | Seizoen | profiel-en-team | `werk/scherm.js:4815` |
| `#beveiliging` | Beveiliging | beveiliging | `werk/scherm.js:1400` |
| `#uitbak` | Wacht op verbinding | werk-scherm (WSC-21) | `werk/scherm.js:152` |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

Geen bestand `achtergrondtaken.md`: de module heeft geen taak op de server. Wat op het toestel herhaald wordt (versturen elke 30 s, de klok
van de timerkaart) staat in [flags en instellingen](flags-en-instellingen.md).

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `werk/werk.webmanifest` | `service` | 2 | 0 |
