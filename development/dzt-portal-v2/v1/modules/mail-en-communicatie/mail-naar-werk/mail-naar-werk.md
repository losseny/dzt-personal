# Module: Mail naar werk

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Mail naar werk maakt van zakelijke mail werk in het portaal, grotendeels zonder klik. De mailronde zet op werkdagen om 08:00 en 13:00 wat DZT moet doen als projecttaak in een project; de eigenaar ziet en verplaatst die taken in Projecten onder Uit mail. De koppelregel hangt gesprekken aan een project; daarna komt elke mail als regel in het projectlog, gaan de bijlagen naar Drive en Documenten; de eigenaar kan met Werk project bij een logregel laten voorstellen. Het werkblok zet tijd voor een zaak uit de mail in de agenda, vanzelf of op een klik. Verder voert de module mailacties uit (todo, potlood, label, teamticket, afsluiting, offertewijziging, heropenen), maakt ze Ongedaan en houdt ze Kleine to-do's bij in PostgreSQL of Notion. Bijna alles begint in de schaduw.

## Afbakening en bestanden

Erbij: de mailronde en Uit mail; de koppelregel; de mailregel in het projectlog en Werk project bij; bijlagen naar Drive; het werkblok (ronde, op zijn klik, leren, dichte dagen) met de gedeelde feestdagen; de uitvoerder van mailacties en Ongedaan; de schrijvers van to-do's; Kleine to-do's in PostgreSQL met de import; het beheerscript `scripts/droogloop-offertewijziging.mjs` (sinds 21 december 2026). De offertewijziging hoort hier alleen bij voor zover de uitvoerder van mailacties hem aanroept (MLN-29).

Niet erbij (zie [koppelingen](koppelingen.md)): de facade-routes en de schermen van DZT Mail (mail-kern); de weging, het plannen van mailacties, de concepten en de offertewijziging zelf (`mail/offertewijziging.mjs`: herkennen, voorstellen, uitvoeren en melden; sinds 21 december 2026, MLW-47 tot en met MLW-49) (mail-weging-en-concepten); het projectlog, de projecten en de documenten zelf (Projecten en werk); de routes van Vandaag en de MCP-tools voor to-do's; de agenda-koppeling (`agenda.mjs`); de klantgegevens (Klanten).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `mail/mailronde.mjs` | De mailronde, Uit mail en verplaatsen, de opdrachtregel | 294 |
| `mail/koppelregel.mjs` | De koppelregel gesprek naar project, `klantSleutels`, het voorstel en zijn keuze | 172 |
| `mail/projectlog-regel.mjs` | De mailregel in het projectlog en Ongedaan | 74 |
| `mail/projectvoorstel.mjs` | Werk project bij: voorstel en Ja of Nee | 88 |
| `mail/projectbijlage.mjs` | Bijlagen naar Drive en Documenten | 77 |
| `mail/planblok.mjs` | Het werkblok: ronde, indeling, slots, leren, op zijn klik, feestdagen | 575 |
| `mail/notion-todo.mjs` | De uitvoerder van mailacties, Ongedaan, schrijvers van to-do's, de Notion-client | 420 |
| `mail/todo-db.mjs` | Kleine to-do's in PostgreSQL met de vorm van Notion, de import en de overstap | 159 |
| `mail/toets-mailronde.mjs` | Toets van de mailronde | 169 |
| `mail/koppelregel-toets.mjs` | Toets van `kies` en `naamKern` | 39 |
| `mail/toets-todo-db.mjs` | Toets van Kleine to-do's in PostgreSQL | 108 |
| `scripts/droogloop-offertewijziging.mjs` | Beheerscript: wat de offertewijziging zou doen voor één klantbericht, alleen lezen; roept `mail/offertewijziging.mjs` en `keurHeropen` aan (MLW-47, MLW-48) | 38 |
| `server.mjs` | De taken, `maakMailrondeRoutes`, `notionTodo`, het werkblok voor Groei en reiskosten | 2411 (deel) |
| `werk/scherm.js` | Uit mail; de knop Ongedaan in het projectlog | 5067 (deel) |
| `mailclient/scherm.js` | Het blok Project in het losse mailvenster | 306 (deel) |
| `mail/routes.mjs` | De facade-routes die deze module aanroepen (mail-kern) | 896 (deel) |
| `werk/projectlog.mjs` | De route Ongedaan van het projectlog | 83 (deel) |
| `migraties/129-mail-planblok.sql` | Kolommen voor het werkblok, `mail_planblok_dag` | 23 |
| `migraties/600-mail-planblok-beleid.sql` | Beleid `planblok` | 8 |
| `migraties/606-offertewijziging.sql` | Acties `offertewijziging` en `heropen`, beleid `offertewijziging` en `offertetodo`, de soort `offertewijziging` in `kantoor_gemeld`; het deel over de offertewijziging dient ook mail-weging-en-concepten (MLW-47 tot en met MLW-49) | 18 |
| `migraties/1210-todo.sql` | Tabel `todo`, flag `todo.postgres` | 25 |
| `migraties/1345-mail-koppelregel.sql` | `mail_koppelregel`, `mail_thread_projects.bron`, beleid | 31 |
| `migraties/1358-mail-projectlog.sql` | `mail_projectlog`, `mail_projectvoorstel`, kolommen op `project_log`, beleid | 43 |
| `migraties/1359-project-alias-doc-geinstalleerd.sql` | `project.alias`, `mail_projectbijlage`, `documenten.herkomst`, beleid | 36 |
| `migraties/1405-mail-ronde.sql` | `mail_ronde_log`, twee flags | 22 |

Routes, taken en schermen van deze module in gedeelde bestanden: `maakMailrondeRoutes` (`server.mjs:931`); de taken `mail-ronde`, `mail-koppelregel`, `mail-projectlog`, `mail-projectbijlage`, `mail-planblok` (`server.mjs:1864-1894`, `server.mjs:1919-1923`) en `voerActiesUit` in `mail-weging` (`server.mjs:1905`); `notionTodo` (`server.mjs:1719-1721`); het werkblok voor Groei (`server.mjs:1010-1011`) en reiskosten (`server.mjs:1926-1931`); de facade-routes in `mail/routes.mjs:662-667`, `mail/routes.mjs:698-711`, `mail/routes.mjs:737-743`; Uit mail in `werk/scherm.js:1912-1942`.

Gelezen, helemaal: de twaalf bestanden uit de opdracht behalve de drie toetsbestanden (daarbij `mail/offertewijziging.mjs`, dat sinds 21 december 2026 bij mail-weging-en-concepten hoort); de migraties 129, 600, 606 (regels 1-20), 1210, 1345, 1358, 1359 en 1405. Gelezen, deels: `mail/toets-mailronde.mjs` en `mail/toets-todo-db.mjs` (de koppen en de beweringen die het zoeken opleverde); `mail/koppelregel-toets.mjs` (helemaal); `server.mjs` (925-935, 1005-1013, 1715-1723, 1860-1935, 460-466 en de regels die het zoeken opleverde); `mail/routes.mjs` (655-712, 736-744); `werk/scherm.js` (1895-1942, 2326-2336); `mailclient/scherm.js` (98-143); `werk/projectlog.mjs` (8, 32, 65-72); `mail/acties.mjs` (108-111, 304-305); `achtergrond.mjs` (39-41, 60, 148); `CLAUDE.md` (1282-1290, 1422-1426, 2010-2025, 3606-3630 en de regels die het zoeken opleverde); `docs/voorstel-doorzetten-inplannen.md` (1-5 en de regels over het werkblok); `mail/toets.mjs` en `kantoor/toets-prijsaanvraag.mjs` (de regels die het zoeken opleverde). Niet gelezen: de bestanden die in [open vragen](open-vragen.md) onder Niet onderzocht staan.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (e-mail gelijk aan `EIGENAAR`, niet het agent-account) | Uit mail lezen en een taak verplaatsen; anders 404 | `mail/mailronde.mjs:239`, `server.mjs:316`, `server.mjs:931` |
| Wie `command` heeft en geen partner is | Ziet de keuze Uit mail op het scherm (de route geeft hem 404 als hij niet de eigenaar is) | `werk/scherm.js:1941` |
| De eigenaar (`isEigenaar`) en editor van de mailbox | Werk project bij: voorstel vragen en Ja of Nee; de open voorstellen in het gespreksblad | `mail/routes.mjs:699`, `mail/routes.mjs:702`, `mail/routes.mjs:707`, `mail/projectvoorstel.mjs:39`, `mail/projectvoorstel.mjs:76` |
| Alleen de eigenaar ziet | Regels in het projectlog uit de mail (`alleen_eigenaar`) | `mail/projectlog-regel.mjs:55`, `mail/projectvoorstel.mjs:84`, `werk/projectlog.mjs:32` |
| `isBaas` in het projectlog | Een mailregel of voorstelregel ongedaan maken | `werk/projectlog.mjs:67` |
| Een actieve gebruiker; bij een gesprek editor van de mailbox | Een werkblok voorstellen, zetten en weghalen | `mail/planblok.mjs:457-468`, `mail/planblok.mjs:453` |
| Eigen toestemming voor de agenda (`potlood.gekoppeld`) | Zonder geen werkblok of potlood in zijn agenda | `mail/planblok.mjs:350`, `mail/planblok.mjs:505`, `mail/notion-todo.mjs:239` |
| Editor van de mailbox van het gesprek | Een mailactie ongedaan maken | `mail/notion-todo.mjs:357-358` |
| De eerste editor van een mailbox | De automaten handelen namens hem: koppeling, logregel, werkblok, actor van mailacties | `mail/koppelregel.mjs:122`, `mail/projectlog-regel.mjs:26-27`, `mail/planblok.mjs:192`, `mail/notion-todo.mjs:189` |
| De rol `eigenaar` in de database | De opdrachtregels van de mailronde en de overstap van to-do's | `mail/mailronde.mjs:276`, `mail/todo-db.mjs:146` |

Welke rechten een rol in productie heeft is `[onbekend]`.

## Functionaliteiten

Meer dan dertig functionaliteiten, daarom in submappen van `functionaliteiten/`: `mailronde/`, `koppelregel/`, `projectlog-en-bijlagen/`, `werkblok/`, `mailacties-en-todos/` en `offertewijziging/`. In `offertewijziging/` staan sinds 21 december 2026 alleen nog de verwijzingen MLN-34 tot en met MLN-36.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| MLN-01 | De mailronde in een tijdvak | schaduw (flag `mail.ronde` false, `mail.ronde.schaduw` true) | [mln-01](functionaliteiten/mailronde/mln-01-de-mailronde-in-een-tijdvak.md) |
| MLN-02 | Welke gesprekken: filter en ontdubbelen | schaduw (zie MLN-01) | [mln-02](functionaliteiten/mailronde/mln-02-welke-gesprekken-filter-en-ontdubbelen.md) |
| MLN-03 | Het oordeel van het model en de keuring | schaduw (zie MLN-01) | [mln-03](functionaliteiten/mailronde/mln-03-het-oordeel-van-het-model-en-de-keuring.md) |
| MLN-04 | Een projecttaak wegschrijven | achter de flag `mail.ronde` (false) | [mln-04](functionaliteiten/mailronde/mln-04-een-projecttaak-wegschrijven.md) |
| MLN-05 | Uit mail in Projecten | aan | [mln-05](functionaliteiten/mailronde/mln-05-uit-mail-in-projecten.md) |
| MLN-06 | Een taak uit mail naar een ander project verplaatsen | aan | [mln-06](functionaliteiten/mailronde/mln-06-een-taak-uit-mail-verplaatsen.md) |
| MLN-07 | De schakelaars van de mailronde op de server | aan (opdrachtregel) | [mln-07](functionaliteiten/mailronde/mln-07-de-schakelaars-van-de-mailronde-op-de-server.md) |
| MLN-08 | De koppelregel: een gesprek vanzelf aan een project hangen | beleid `koppelregel` (`schaduw`); flag `crm.postgres` (false) | [mln-08](functionaliteiten/koppelregel/mln-08-de-koppelregel-een-gesprek-vanzelf-aan-een-project-hangen.md) |
| MLN-09 | Bij welk project? in het gespreksblad en zijn keuze | aan | [mln-09](functionaliteiten/koppelregel/mln-09-bij-welk-project-in-het-gespreksblad.md) |
| MLN-10 | De klant bij een mailadres | aan | [mln-10](functionaliteiten/koppelregel/mln-10-de-klant-bij-een-mailadres.md) |
| MLN-11 | Een mailregel in het projectlog | beleid `projectlog` (`schaduw`) | [mln-11](functionaliteiten/projectlog-en-bijlagen/mln-11-een-mailregel-in-het-projectlog.md) |
| MLN-12 | Een mailregel of voorstelregel ongedaan maken | aan | [mln-12](functionaliteiten/projectlog-en-bijlagen/mln-12-een-mailregel-ongedaan-maken.md) |
| MLN-13 | Werk project bij: een voorstel vragen | aan | [mln-13](functionaliteiten/projectlog-en-bijlagen/mln-13-werk-project-bij-een-voorstel-vragen.md) |
| MLN-14 | Ja of Nee op een projectvoorstel | aan | [mln-14](functionaliteiten/projectlog-en-bijlagen/mln-14-ja-of-nee-op-een-projectvoorstel.md) |
| MLN-15 | Bijlagen van gekoppelde mail naar Drive en Documenten | beleid `projectbijlage` (`schaduw`) | [mln-15](functionaliteiten/projectlog-en-bijlagen/mln-15-bijlagen-van-gekoppelde-mail-naar-drive-en-documenten.md) |
| MLN-16 | De planblokronde: werkblokken in de agenda | beleid `planblok` (`schaduw`) | [mln-16](functionaliteiten/werkblok/mln-16-de-planblokronde-werkblokken-in-de-agenda.md) |
| MLN-17 | De agenda indelen en een vrij slot zoeken | aan (onderdeel van MLN-16 en MLN-20) | [mln-17](functionaliteiten/werkblok/mln-17-de-agenda-indelen-en-een-vrij-slot-zoeken.md) |
| MLN-18 | De duur van een werkblok leren | beleid `planblok` (`schaduw`), via MLN-16 | [mln-18](functionaliteiten/werkblok/mln-18-de-duur-leren-uit-zijn-aanpassingen.md) |
| MLN-19 | Dagen die niet gepland werden | aan, ook in de schaduw | [mln-19](functionaliteiten/werkblok/mln-19-dagen-die-niet-gepland-werden.md) |
| MLN-20 | Inplannen op zijn klik: een voorstel | aan | [mln-20](functionaliteiten/werkblok/mln-20-inplannen-op-zijn-klik-een-voorstel.md) |
| MLN-21 | Inplannen op zijn klik: het werkblok zetten | aan | [mln-21](functionaliteiten/werkblok/mln-21-inplannen-op-zijn-klik-zetten.md) |
| MLN-22 | Een werkblok van een todo, stap of leerstuk weghalen | aan | [mln-22](functionaliteiten/werkblok/mln-22-een-werkblok-van-een-todo-of-stap-weghalen.md) |
| MLN-23 | Werkblokken per gesprek voor de werklijst | aan | [mln-23](functionaliteiten/werkblok/mln-23-werkblokken-per-gesprek-voor-de-werklijst.md) |
| MLN-24 | Feestdagen, vrij en sport: gedeelde regels | aan | [mln-24](functionaliteiten/werkblok/mln-24-feestdagen-vrij-en-sport-gedeelde-regels.md) |
| MLN-25 | De uitvoerder van mailacties: een todo uit de mail | beleid per actie (andere module) | [mln-25](functionaliteiten/mailacties-en-todos/mln-25-de-uitvoerder-van-mailacties-een-todo-uit-de-mail.md) |
| MLN-26 | Een potlood in de agenda | beleid per actie; eigen toestemming | [mln-26](functionaliteiten/mailacties-en-todos/mln-26-een-potlood-in-de-agenda.md) |
| MLN-27 | Factuurlabel en orderlabel in Gmail | beleid per actie; flag `mail.gmail` (false) | [mln-27](functionaliteiten/mailacties-en-todos/mln-27-factuurlabel-en-orderlabel-in-gmail.md) |
| MLN-28 | Een teamticket uit de mail | beleid per actie; weg via flag `werk.schrijver` (false) | [mln-28](functionaliteiten/mailacties-en-todos/mln-28-een-teamticket.md) |
| MLN-29 | Afsluitconcept, offertewijziging en heropenen uitvoeren | beleid per actie | [mln-29](functionaliteiten/mailacties-en-todos/mln-29-afsluitconcept-offertewijziging-en-heropenen-uitvoeren.md) |
| MLN-30 | Een mailactie ongedaan maken | aan | [mln-30](functionaliteiten/mailacties-en-todos/mln-30-een-mailactie-ongedaan-maken.md) |
| MLN-31 | Een losse todo, een todo uit het gesprek of heropenen | aan (de aanroeper beslist) | [mln-31](functionaliteiten/mailacties-en-todos/mln-31-een-todo-maken-of-heropenen.md) |
| MLN-32 | Kleine to-do's in PostgreSQL of Notion | flag `todo.postgres` (false) | [mln-32](functionaliteiten/mailacties-en-todos/mln-32-kleine-to-dos-in-postgresql-of-notion.md) |
| MLN-33 | De import en de overstap van to-do's | aan (opdrachtregel) | [mln-33](functionaliteiten/mailacties-en-todos/mln-33-de-import-en-de-overstap-van-to-dos.md) |
| MLN-34 | Een offertewijziging herkennen | verplaatst naar MLW-47 | [mln-34](functionaliteiten/offertewijziging/mln-34-een-offertewijziging-herkennen.md) |
| MLN-35 | De twee concepten voorstellen, met de woordtoets | verplaatst naar MLW-48 | [mln-35](functionaliteiten/offertewijziging/mln-35-de-twee-concepten-voorstellen-met-de-woordtoets.md) |
| MLN-36 | De offertewijziging uitvoeren en melden | verplaatst naar MLW-49 | [mln-36](functionaliteiten/offertewijziging/mln-36-de-offertewijziging-uitvoeren-en-melden.md) |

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

Geen `offline-en-toestellen.md`: deze module bewaart niets op het toestel en heeft geen wachtrij.

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing (zie de laatste alinea). De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/droogloop-offertewijziging.mjs` | `uitrol-en-bewaking` | 2 | 1 |

**Weg naar een andere module (21 december 2026):** `mail/offertewijziging.mjs` (257 regels) hoort sinds het besluit van Losseny van 21 december 2026 (*"alles klopt"* op het advies van Claude) bij de module mail-weging-en-concepten, omdat het zelf vooral bestanden van die module gebruikt. De beschrijvingen MLN-34, MLN-35 en MLN-36 zijn daar MLW-47, MLW-48 en MLW-49 geworden; hier staat alleen nog een verwijzing. MLN-29 blijft: de uitvoerder van mailacties in `mail/notion-todo.mjs` roept `voerWijzigingUit` aan. Het beheerscript `scripts/droogloop-offertewijziging.mjs` blijft bij deze module. Op 21 december 2026 is `mail/offertewijziging.mjs` opnieuw helemaal gelezen voor de beschrijving in de nieuwe module.

**De tabel onder Afbakening en bestanden (21 december 2026):** `mail/offertewijziging.mjs` staat er niet meer in; het hoort bij mail-weging-en-concepten. `migraties/606-offertewijziging.sql` blijft in de tabel, omdat de migratie niet alleen de offertewijziging dient: ze voegt ook de actie `heropen` toe en het beleid `offertetodo` voor heropenen en Klaar naar Waiting (`migraties/606-offertewijziging.sql:4-5`, `migraties/606-offertewijziging.sql:8-11`). Die tak voert deze module uit (MLN-29, `mail/notion-todo.mjs:211-213`). De migratie staat ook al in de tabel van mail-weging-en-concepten. `scripts/droogloop-offertewijziging.mjs` (38 regels) is aan de tabel toegevoegd, omdat het sinds 21 december 2026 bij deze module hoort. Erbij, Niet erbij en Wie mag wat noemen de offertewijziging zelf niet meer als deel van deze module; de lijst van functionaliteiten zet MLN-34, MLN-35 en MLN-36 op "verplaatst naar MLW-47", "MLW-48" en "MLW-49".
