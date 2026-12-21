# Module: Vandaag en dag

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de
hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module zegt de eigenaar wat er openstaat en hoe zijn dag eruitziet. Open is één lijst op de server met mail, taken, stappen, tickets, uren en facturen, met een rang en een reden per zaak. De dag levert het moment van de dag, het dagplan, weer, verkeer, de klantbriefing, de voorbereidingscheck, reis, de denktank en de live rit. Daaromheen staan de todo's, de takenlijst `/tekst` voor iedereen, de meetingvoorbereiding met Klaargezet, de pushbundels met urgent en de vertrekmelding. Ook de koppeling met Google Agenda hoort erbij. Sinds 21 december 2026 hoort ook `jedag.js` erbij: de rekenregels in de browser die uit Open en de dag de voorstellen, de opening per moment, het dagplan en de autostand van het startscherm maken. De schermen in Command (`#open`, `#dagbeeld`) zijn op het portaal doorgestuurd naar Home; de gegevens gaan nu vooral naar de Home van het portaal, het startscherm, Chief en Claude.

## Afbakening en bestanden

Erbij: alles in `vandaag/`, `dag/` en `meldingen/`, plus `agenda.mjs`, `voorbereiding.mjs`, `klaargezet.mjs`, `scripts/meldingen.mjs` en sinds 21 december 2026 `jedag.js`; de routes, taken en schermdelen hieronder.

Niet erbij (zie [koppelingen](koppelingen.md)): het startscherm `#vandaag`, de momentkaart en de autostand als schermen in `app.js` (module command; de rekenregels in `jedag.js` horen wel hier); de Home van het portaal (module schil-en-home); de opener en de motor van het Kantoor (module kantoor-motor); de MCP-tools zelf (module assistent-en-gesprek); de koppelroutes voor de agenda in `uren.mjs` (module uren).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `vandaag/open.mjs` | Open: bronnen, ontdubbelen, rang, weging, groepen, tickets stil, uren en facturen, rust, de route | 748 |
| `vandaag/context.mjs` | Context per mail, de kern, het werkblok met zijn zaak | 187 |
| `vandaag/wie.mjs` | Wie het doet; de gesprekken per zaak | 319 |
| `vandaag/dag.mjs` | Je dag uit code en de zin van het model | 228 |
| `vandaag/moment.mjs` | Dagsoort, moment, dagplan, deelnemers en de link van een call | 306 |
| `vandaag/overzicht.mjs` | Deadlines, team, Cc-vragen, verstuurd, lopende zaken | 261 |
| `vandaag/todo.mjs` | `GET` en `POST /api/todo` | 204 |
| `vandaag/doorzet.mjs` | `POST /api/doorzetten` | 130 |
| `vandaag/dashboard.mjs` | Het dashboard in één oogopslag | 73 |
| `vandaag/takenlijst.mjs` | De takenlijst met eigen toets | 116 |
| `vandaag/tekst.html`, `vandaag/tekst.js` | De pagina Mijn taken | 33, 74 |
| `dag/routes.mjs` | Twintig routes van de dag, de vertrekmelding, het werkblok en Chiefs context | 1177 |
| `dag/kern.mjs` | Weer, vertrek, briefing, navigatie (puur) | 360 |
| `dag/voorbereiding.mjs` | De voorbereidingscheck, QR, plek (puur, met SQL) | 342 |
| `dag/reis.mjs` | De reislezers | 323 |
| `dag/lijst.mjs` | De deelnemerslijst | 183 |
| `dag/denktank.mjs`, `dag/denktank-cli.mjs` | De denktank en zijn schakelaar | 212, 20 |
| `dag/agendapunt.mjs` | Achtergrond bij een agendapunt zonder klant | 103 |
| `meldingen/bundel.mjs` | Bundels, urgent, de vertrekmelding | 281 |
| `agenda.mjs` | Google Agenda lezen, koppelen, potlood, vrije momenten | 343 |
| `voorbereiding.mjs` | De inhoud van de meetingvoorbereiding | 168 |
| `klaargezet.mjs` | Klaargezet op Home | 36 |
| `scripts/meldingen.mjs` | De pushschakelaars zetten en de stand van de meldingen lezen (`npm run meldingen`) | 61 |
| `jedag.js` | De rekenregels van Je dag en het startscherm in de browser (`globalThis.jeDag`): de Je dag-kaart, de voorstellen, de opening per moment, het dagplan, de autostand, vertrek en naar huis, de korte opening, spraak verbeteren | 855 |
| `migraties/207-open.sql`, `208-open-rust.sql`, `1230-open-kern.sql` | `linear_stil`, `open_rust`, `open_kern` | 12, 9, 15 |
| `migraties/501-meldingen.sql`, `511-bundels.sql`, `512-bundels-nacht.sql`, `513-push-vertrek.sql` | `push_dag`, `push_urgent`, `push_vertrek` en de pushflags | 15, 29, 7, 26 |
| `migraties/901-denktank.sql`, `1286-meeting-klaar.sql` | `denktank`, `meeting_klaar` | 22, 11 |
| `server.mjs` | De aansluiting, de sloten, de bundel- en voorbereidingstaak | 2411 (deel) |
| `app.js` | De schermen Open, Je dag, QR, Lijst en het oude Vandaag | 10624 (deel) |
| Toetsen: `vandaag/toets.mjs`, `vandaag/toets-moment.mjs`, `dag/toets.mjs`, `dag/toets-reis.mjs`, `dag/toets-werkblok.mjs`, `dag/toets-denktank.mjs`, `dag/toets-agendapunt.mjs`, `meldingen/toets.mjs` | zie [toetsen](toetsen.md) | 1583, 1160, 552, 378, 173, 215, 16, 415 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:267-268` en `server.mjs:283-287` (sloten op het portaal), `server.mjs:380` (agent-routes), `server.mjs:598-635` (Open, todo's en lezers), `server.mjs:938`, `server.mjs:989`, `server.mjs:1042-1046`, `server.mjs:1076` (routes), `server.mjs:1116` (`ZONDER_BON`), `server.mjs:1233` (`/tekst`), `server.mjs:1613` en `server.mjs:1637` (Open oud na een schrijfactie), `server.mjs:1678-1690` (voorladen, tips, bundel, voorbereiding), `server.mjs:2093-2099` (taak `bundel`), `server.mjs:2316-2322` (taak `meeting-voorbereiding`); `app.js:117` (doorsturen), `app.js:366-368` (`SCHERMEN`), `app.js:3500-3650`, `app.js:3855-3910`, `app.js:7636-7833`, `app.js:7834`; `dzt-schil.js:1007-1013` (het icoon naar `/tekst`). Voor `jedag.js`: `server.mjs:1196` (`GET /jedag.js`), `index.html:1877` (geladen vóór `app.js`), `sw.js:12` (in de schil van de servicewerker van Command); de aanroepen in `app.js` staan per functionaliteit (VND-60 tot en met VND-67).

Gelezen, helemaal: alle niet-toetsbestanden in `vandaag/` en `meldingen/`, `dag/routes.mjs`, `agenda.mjs`, `klaargezet.mjs`, `dag/denktank-cli.mjs`, `scripts/meldingen.mjs`, de negen migraties hierboven. Gelezen, deels: `dag/kern.mjs` (kop, exports, 86-101, 130-200, 330-345), `dag/voorbereiding.mjs` (kop, exports, 140-150), `dag/reis.mjs` (1-32 en exports), `dag/lijst.mjs` (1-35 en exports), `dag/denktank.mjs` (1-30, 155-212), `dag/agendapunt.mjs` (1-25 en exports), `voorbereiding.mjs` (kop en exports); `server.mjs` (de regels hierboven); `app.js` (de regels hierboven en losse regels uit zoekopdrachten); `mcp-tools.mjs:88-125`, `mcp-tools.mjs:188-215`, `mcp-tools.mjs:300-315`; `urenmcp/mcp.mjs:1115-1140`; `package.json:82`; `db.mjs:13-26`; `geheimen.mjs:17-18`, `geheimen.mjs:58-75`; `app.js:4285-4307`; `CLAUDE.md:875-960`, `997-1003`, `1138-1142`, `1186-1192`, `1257-1275`, `1392-1400`; van de toetsen de koppen van de blokken. Op 21 december 2026 helemaal gelezen: `jedag.js`; daarbij de aanroepen in `app.js` (`app.js:84`, `app.js:366-367`, `app.js:3618-3623`, `app.js:3651`, `app.js:3655`, `app.js:3684`, `app.js:3785`, `app.js:4017`, `app.js:6683-6688`, `app.js:6833`, `app.js:6839`, `app.js:7009`, `app.js:7034-7040`, `app.js:7185-7187`, `app.js:7342`, `app.js:7514`, `app.js:7554-7611`, `app.js:7626`, `app.js:7923`, `app.js:9978-9990`, `app.js:10009`, `app.js:10097-10120`) en van `vandaag/toets.mjs` en `vandaag/toets-moment.mjs` de blokken die `jedag.js` laden. Niet gelezen: `kantoor/`, `mail/`, `werk/` en `docs/` (buiten de afbakening, zie [open vragen](open-vragen.md)).

## Wie mag wat

Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`) | Open lezen en rust zetten; todo's lezen en wijzigen; doorzetten; alle routes van `dag/`; Klaargezet | `vandaag/open.mjs:640`, `vandaag/todo.mjs:84`, `vandaag/todo.mjs:117`, `vandaag/doorzet.mjs:98`, `dag/routes.mjs:477`, `klaargezet.mjs:26` |
| De eigenaar met een echte Access-inlog | Privé-titels in Je dag | `dag/routes.mjs:955`, `server.mjs:1595` |
| `werk.gebruiken` of `werk.eigen` (geen agent) | De takenlijst lezen en afvinken; met `werk.gebruiken` de link naar de projecttaak | `vandaag/takenlijst.mjs:46`, `vandaag/takenlijst.mjs:52` |
| Het agent-account (MCP) | `GET /api/moment`, `/api/dag`, `/api/open`, `/api/todo` en `POST /api/todo`; geen Signalen, geen privé-titels, geen Klaargezet, geen takenlijst | `server.mjs:380`, `vandaag/open.mjs:682-686`, `dag/routes.mjs:955`, `klaargezet.mjs:26`, `vandaag/takenlijst.mjs:46` |
| Rechten die bronnen van Open aanzetten | `mail.gebruiken` (mail), `uur.goedkeuren` (weken), `rit.eigen` (ritten), `uur.eigen` (twijfel-uren), `factuur.lezen` (facturen) | `server.mjs:625-626` |
| Het portaal | `/api/takenlijst` en `/tekst` voor iedereen die het portaal mag; `/api/klaargezet`, `/api/meetingvoorbereiding`, `/api/overzicht` alleen voor de eigenaar | `server.mjs:267-268`, `server.mjs:283`, `server.mjs:287` |
| Pushmeldingen | Alleen naar de toestellen van de eigenaar | `meldingen/bundel.mjs:6`, `meldingen/bundel.mjs:100` |

## Functionaliteiten

Meer dan dertig, dus in groepen: [open/](functionaliteiten/open/) (Open), [todo-en-takenlijst/](functionaliteiten/todo-en-takenlijst/), [je-dag-en-moment/](functionaliteiten/je-dag-en-moment/), [dag-logistiek/](functionaliteiten/dag-logistiek/) (de dag: weer, verkeer, briefing, check, reis, denktank), [voorbereiding/](functionaliteiten/voorbereiding/) (meetingvoorbereiding en Klaargezet), [meldingen/](functionaliteiten/meldingen/), [agenda/](functionaliteiten/agenda/) en [jedag/](functionaliteiten/jedag/) (de rekenregels in `jedag.js`, VND-60 tot en met VND-67).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| VND-01 | De lijst Open opbouwen op de server | aan | [vnd-01](functionaliteiten/open/vnd-01-de-lijst-open-opbouwen-op-de-server.md) |
| VND-02 | Te doen: ontdubbelen en de rang | aan | [vnd-02](functionaliteiten/open/vnd-02-te-doen-ontdubbelen-en-rang.md) |
| VND-03 | Ruis en herhaalmails uit Open | aan | [vnd-03](functionaliteiten/open/vnd-03-ruis-en-herhaalmails-eruit.md) |
| VND-04 | De weging binnen een rang | aan | [vnd-04](functionaliteiten/open/vnd-04-de-weging-binnen-een-rang.md) |
| VND-05 | De groepen van Open | aan | [vnd-05](functionaliteiten/open/vnd-05-de-groepen-van-open.md) |
| VND-06 | Tickets, stil en Nieuw van een klant, met Laat | aan | [vnd-06](functionaliteiten/open/vnd-06-tickets-stil-en-nieuw-van-een-klant.md) |
| VND-07 | Uren en facturen op Open | aan; facturen alleen voor de eigenaar | [vnd-07](functionaliteiten/open/vnd-07-uren-en-facturen-op-open.md) |
| VND-08 | Context en de kern per mail | aan; de kern achter `mail.weging` (`false`) | [vnd-08](functionaliteiten/open/vnd-08-context-en-de-kern-per-mail.md) |
| VND-09 | Wie het doet | aan | [vnd-09](functionaliteiten/open/vnd-09-wie-het-doet.md) |
| VND-10 | Herinner me en Later | aan | [vnd-10](functionaliteiten/open/vnd-10-herinner-me-en-later.md) |
| VND-11 | Volgende afspraak, wat gelezen is en wat Chief deed | aan | [vnd-11](functionaliteiten/open/vnd-11-volgende-afspraak-gelezen-en-wat-chief-deed.md) |
| VND-12 | Het scherm Open in Command | doorgestuurd | [vnd-12](functionaliteiten/open/vnd-12-het-scherm-open-in-command.md) |
| VND-13 | Doorzetten naar een collega | aan; Service of Linear volgens `werk.schrijver` | [vnd-13](functionaliteiten/open/vnd-13-doorzetten-naar-een-collega.md) |
| VND-14 | Het dashboard in één oogopslag | aan (alleen MCP) | [vnd-14](functionaliteiten/open/vnd-14-het-dashboard-in-een-oogopslag.md) |
| VND-15 | Todo's lezen | aan | [vnd-15](functionaliteiten/todo-en-takenlijst/vnd-15-todos-lezen.md) |
| VND-16 | Een todo afhandelen | aan | [vnd-16](functionaliteiten/todo-en-takenlijst/vnd-16-een-todo-afhandelen.md) |
| VND-17 | Een todo maken uit een meeting of uit het gesprek | aan | [vnd-17](functionaliteiten/todo-en-takenlijst/vnd-17-een-todo-maken-uit-meeting-of-gesprek.md) |
| VND-18 | Een todo plannen | aan | [vnd-18](functionaliteiten/todo-en-takenlijst/vnd-18-een-todo-plannen.md) |
| VND-19 | De takenlijst lezen | aan | [vnd-19](functionaliteiten/todo-en-takenlijst/vnd-19-de-takenlijst-lezen.md) |
| VND-20 | Een regel van de takenlijst afvinken | aan | [vnd-20](functionaliteiten/todo-en-takenlijst/vnd-20-een-regel-afvinken.md) |
| VND-21 | De pagina Mijn taken (`/tekst`) | aan | [vnd-21](functionaliteiten/todo-en-takenlijst/vnd-21-de-pagina-mijn-taken.md) |
| VND-22 | Het moment van de dag en de dagsoort | aan | [vnd-22](functionaliteiten/je-dag-en-moment/vnd-22-het-moment-en-de-dagsoort.md) |
| VND-23 | Het dagplan | aan | [vnd-23](functionaliteiten/je-dag-en-moment/vnd-23-het-dagplan.md) |
| VND-24 | Privé-titels in Je dag | aan | [vnd-24](functionaliteiten/je-dag-en-moment/vnd-24-prive-titels-in-je-dag.md) |
| VND-25 | Je dag uit code: Let op, Misschien vergeten en de zin | aan (via de opener van het Kantoor) | [vnd-25](functionaliteiten/je-dag-en-moment/vnd-25-je-dag-uit-code-let-op-en-vergeten.md) |
| VND-26 | Het overzicht: deadlines, team, verstuurd en lopende zaken | aan | [vnd-26](functionaliteiten/je-dag-en-moment/vnd-26-het-overzicht-deadlines-team-zaken.md) |
| VND-27 | Het scherm Je dag | doorgestuurd | [vnd-27](functionaliteiten/je-dag-en-moment/vnd-27-het-scherm-je-dag.md) |
| VND-28 | Het oude scherm Vandaag | niet getoond | [vnd-28](functionaliteiten/je-dag-en-moment/vnd-28-het-oude-scherm-vandaag.md) |
| VND-29 | Het weer thuis en op de bestemming | aan | [vnd-29](functionaliteiten/dag-logistiek/vnd-29-weer.md) |
| VND-30 | Verkeer, vertrektijd en het budget voor Google Routes | aan | [vnd-30](functionaliteiten/dag-logistiek/vnd-30-verkeer-vertrektijd-en-routesbudget.md) |
| VND-31 | De klantbriefing | aan | [vnd-31](functionaliteiten/dag-logistiek/vnd-31-de-klantbriefing.md) |
| VND-32 | De voorbereidingscheck | aan | [vnd-32](functionaliteiten/dag-logistiek/vnd-32-de-voorbereidingscheck.md) |
| VND-33 | Een concept voor de aanwezigheidslijst | aan | [vnd-33](functionaliteiten/dag-logistiek/vnd-33-concept-voor-de-aanwezigheidslijst.md) |
| VND-34 | De QR voor toegang of parkeren | aan | [vnd-34](functionaliteiten/dag-logistiek/vnd-34-de-qr-voor-toegang-of-parkeren.md) |
| VND-35 | De deelnemerslijst van een training | aan | [vnd-35](functionaliteiten/dag-logistiek/vnd-35-de-deelnemerslijst.md) |
| VND-36 | Het werkblok met zijn zaak | aan | [vnd-36](functionaliteiten/dag-logistiek/vnd-36-het-werkblok-met-zijn-zaak.md) |
| VND-37 | De meetingkaart en de keuze vooraf | aan | [vnd-37](functionaliteiten/dag-logistiek/vnd-37-de-meetingkaart-en-de-keuze-vooraf.md) |
| VND-38 | Navigeer en het kaartje van de bestemming | aan | [vnd-38](functionaliteiten/dag-logistiek/vnd-38-navigeer-en-het-kaartje.md) |
| VND-39 | Volg mijn rit | aan | [vnd-39](functionaliteiten/dag-logistiek/vnd-39-volg-mijn-rit.md) |
| VND-40 | Ter plaatse of weg | aan | [vnd-40](functionaliteiten/dag-logistiek/vnd-40-ter-plaatse-of-weg.md) |
| VND-41 | Naar huis | aan | [vnd-41](functionaliteiten/dag-logistiek/vnd-41-naar-huis.md) |
| VND-42 | Reis: hotel, huurauto en vlucht | aan | [vnd-42](functionaliteiten/dag-logistiek/vnd-42-reis-hotel-huurauto-vlucht.md) |
| VND-43 | De reisbijlage | aan | [vnd-43](functionaliteiten/dag-logistiek/vnd-43-de-reisbijlage.md) |
| VND-44 | Chiefs context uit de dag | aan (geen route) | [vnd-44](functionaliteiten/dag-logistiek/vnd-44-chiefs-context-uit-de-dag.md) |
| VND-45 | De denktank | flag `dag.denktank` (`true`) | [vnd-45](functionaliteiten/dag-logistiek/vnd-45-de-denktank.md) |
| VND-46 | De ochtendronde van meetingvoorbereidingen | aan (taak) | [vnd-46](functionaliteiten/voorbereiding/vnd-46-de-ochtendronde-van-meetingvoorbereidingen.md) |
| VND-47 | Achtergrond bij een agendapunt zonder klant | aan (taak, met model) | [vnd-47](functionaliteiten/voorbereiding/vnd-47-achtergrond-bij-een-agendapunt-zonder-klant.md) |
| VND-48 | Voorbereid: de meetings van vandaag met documenten | aan | [vnd-48](functionaliteiten/voorbereiding/vnd-48-voorbereid-met-documenten.md) |
| VND-49 | Klaargezet op Home | aan | [vnd-49](functionaliteiten/voorbereiding/vnd-49-klaargezet-op-home.md) |
| VND-50 | De bundels: ochtend, na de lunch en afsluiten | flags `cc.push.bundel-*` (beginwaarde uit oude flags) | [vnd-50](functionaliteiten/meldingen/vnd-50-de-bundels.md) |
| VND-51 | Het weekbericht op maandag | flag `cc.push.week` (idem) | [vnd-51](functionaliteiten/meldingen/vnd-51-het-weekbericht.md) |
| VND-52 | Urgent tussendoor | flag `cc.push.urgent` (idem) | [vnd-52](functionaliteiten/meldingen/vnd-52-urgent-tussendoor.md) |
| VND-53 | De vertrekmelding | schaduw (`cc.push.vertrek` `false`, `cc.push.vertrek-meten` `true`) | [vnd-53](functionaliteiten/meldingen/vnd-53-de-vertrekmelding.md) |
| VND-54 | De agenda lezen | aan | [vnd-54](functionaliteiten/agenda/vnd-54-de-agenda-lezen.md) |
| VND-55 | Een Google-koppeling per medewerker | aan (met Web-client) | [vnd-55](functionaliteiten/agenda/vnd-55-een-google-koppeling-per-medewerker.md) |
| VND-56 | Potlood en Plan in agenda | aan | [vnd-56](functionaliteiten/agenda/vnd-56-potlood-en-plan-in-agenda.md) |
| VND-57 | Vrije momenten | aan | [vnd-57](functionaliteiten/agenda/vnd-57-vrije-momenten.md) |
| VND-58 | De Google-client instellen en de oude koppeling | aan (opdrachtregel) | [vnd-58](functionaliteiten/agenda/vnd-58-de-google-client-instellen.md) |
| VND-59 | De stand van de meldingen lezen met een script | aan (opdrachtregel) | [vnd-59](functionaliteiten/meldingen/vnd-59-de-stand-van-de-meldingen-lezen.md) |
| VND-60 | De Je dag-kaart: samenvatting, Let op en Misschien vergeten | niet in beeld | [vnd-60](functionaliteiten/jedag/vnd-60-de-je-dag-kaart.md) |
| VND-61 | Voorstellen uit Open voor het startscherm | aan | [vnd-61](functionaliteiten/jedag/vnd-61-voorstellen-uit-open-voor-het-startscherm.md) |
| VND-62 | De opening per moment | aan | [vnd-62](functionaliteiten/jedag/vnd-62-de-opening-per-moment.md) |
| VND-63 | Het dagplan en de regels op locatie | aan | [vnd-63](functionaliteiten/jedag/vnd-63-het-dagplan-en-de-regels-op-locatie.md) |
| VND-64 | Vertrek, naar huis, Flitsmeister en hoe vaak verversen | aan; Flitsmeister alleen op Android | [vnd-64](functionaliteiten/jedag/vnd-64-vertrek-naar-huis-en-flitsmeister.md) |
| VND-65 | De gegevens van de autostand | aan | [vnd-65](functionaliteiten/jedag/vnd-65-de-gegevens-van-de-autostand.md) |
| VND-66 | De korte opening op Je dag | aan (gebruikt door Je dag, `#dagbeeld`) | [vnd-66](functionaliteiten/jedag/vnd-66-de-korte-opening-op-je-dag.md) |
| VND-67 | Spraak verbeteren | aan (gebruikt door de microfoon van het Kantoor) | [vnd-67](functionaliteiten/jedag/vnd-67-spraak-verbeteren.md) |

## Routes per functionaliteit

| Route | Vindplaats | Functionaliteit |
|---|---|---|
| `GET /api/open` | `vandaag/open.mjs:692` | VND-01 (en 02-11) |
| `POST /api/open` | `vandaag/open.mjs:713` | VND-10 (rust), VND-06 (Laat) |
| `POST /api/doorzetten` | `vandaag/doorzet.mjs:97` | VND-13 |
| `GET /api/todo` | `vandaag/todo.mjs:83` | VND-15 |
| `POST /api/todo` | `vandaag/todo.mjs:116` | VND-16, VND-17, VND-18 |
| `GET /api/takenlijst` | `vandaag/takenlijst.mjs:57` | VND-19 |
| `POST /api/takenlijst` | `vandaag/takenlijst.mjs:64` | VND-20 |
| `GET /api/moment` | `dag/routes.mjs:850` | VND-22, VND-23 |
| `GET /api/dagtitels` | `dag/routes.mjs:953` | VND-24 |
| `GET /api/overzicht` | `dag/routes.mjs:866` | VND-26 |
| `GET /api/dag` | `dag/routes.mjs:1083` | VND-29, 30, 31, 32, 36, 37, 38 |
| `GET /api/routesteller` | `dag/routes.mjs:963` | VND-30 |
| `GET /api/klantbriefing/:id` | `dag/routes.mjs:682` | VND-31 |
| `POST /api/voorbereiding` | `dag/routes.mjs:1152` | VND-33 |
| `GET /api/qr` | `dag/routes.mjs:792` | VND-34, VND-35 (plaatje) |
| `GET /api/lijst` | `dag/routes.mjs:824` | VND-35 |
| `GET /api/meeting`, `POST /api/meeting` | `dag/routes.mjs:692`, `dag/routes.mjs:697` | VND-37 |
| `GET /api/tegel` | `dag/routes.mjs:973` | VND-38 |
| `POST /api/onderweg` | `dag/routes.mjs:998` | VND-39 |
| `POST /api/afstand` | `dag/routes.mjs:1026` | VND-40 |
| `POST /api/naarhuis` | `dag/routes.mjs:1052` | VND-41 |
| `GET /api/reis` | `dag/routes.mjs:730` | VND-42 |
| `GET /api/reisbijlage` | `dag/routes.mjs:765` | VND-43 |
| `GET /api/denktank` | `dag/routes.mjs:716` | VND-45 |
| `POST /api/meetingvoorbereiding` | `dag/routes.mjs:614` | VND-46, VND-47 |
| `GET /api/meetingvoorbereiding` | `dag/routes.mjs:662` | VND-48 |
| `GET /api/klaargezet`, `GET /api/klaargezet/:id` | `klaargezet.mjs:28`, `klaargezet.mjs:29` | VND-49 |
| `/tekst`, `/tekst.js` (pagina) | `server.mjs:1233` | VND-21 |
| `npm run meldingen` (opdracht op de server) | `package.json:82`, `scripts/meldingen.mjs:19-33` | VND-50, VND-51, VND-52, VND-53 (schakelaars), VND-59 (stand) |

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

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/meldingen.mjs` | `uitrol-en-bewaking` | 0 | 1 |

Beschreven op 21 december 2026 in VND-59 (nieuw) en in VND-50, VND-51, VND-52 en VND-53 (de schakelaars).

**`jedag.js` erbij:** besluit Losseny, 21 december 2026 (*"alles klopt"* op het advies van Claude): `jedag.js` gaat van de module command naar deze module. Het bestand wordt gebruikt door Command (`app.js`, `index.html`, `sw.js`) en door de server van deze module (`vandaag/moment.mjs`, `vandaag/open.mjs`, in hun commentaar); de toetsen staan in `vandaag/`. De toewijzing in `scripts/indeling.py` is aangepast. Op 21 december 2026 is het bestand helemaal gelezen en beschreven in VND-60 tot en met VND-67 (nieuw, groep `jedag/`). CMD-42, CMD-43 en CMD-44 in command verwijzen nu naar VND-66, VND-60 en VND-67; de andere functionaliteiten van het startscherm in command blijven daar en verwijzen hierheen.
