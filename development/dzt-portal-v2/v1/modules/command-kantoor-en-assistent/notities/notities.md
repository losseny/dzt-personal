# Module: Notities

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Notities laat een gebruiker notities schrijven per project, per klant of algemeen, gedeeld met het team of privé. Elke vorige versie blijft bewaard; de notitie bewaart vanzelf, werkt offline in Command en heeft een keuze bij een conflict. Voor de eigenaar komt daar een laag bovenop: een ronde met een taalmodel zet uit zijn notities afspraken, open vragen, stappen en mailvoorstellen in een klantdossier; stappen op Ja worden een projecttaak of een todo in Kleine to-do's. Het scherm staat in Command (`#notities`, `#notitie/<id>`, `#voorbereiden/<klant>`) op `app.dztechnologies.dev` en in het portaal (`/#notities`) op `portal.dztechnologies.dev`, daar alleen voor de eigenaar. Een kopie naar Notion en een eerdere AI-check staan nog in de code maar worden door de server niet aangeroepen.

## Afbakening en bestanden

Erbij: notities lezen, maken, wijzigen, aanvullen, terugzetten en weghalen; privé; projectherkenning bij een notitie; de synchronisatie met `?sinds=` en de offline kopie van notities in Command; de foto van een notitieblok; vragen bij een notitie; Voorbereiden; het klantdossier uit notities (lezen, zelf invullen, besluiten, de ronde, todo zonder Ja, mailvoorstellen, push, de uurronde naar projecttaak en Kleine to-do's); de Notion-kopie en het beheer ervan; de AI-check; de vaste uuid voor meeting- en voorbereidingsnotities; de notitieschermen in Command en het portaal.

Niet erbij (zie [koppelingen](koppelingen.md)): ingesproken notities (`stemnotitie/`), de Wispr-lezer, het verslag na een meeting en projectnotities (`werk/projectnotitie.mjs`), de meetingvoorbereiding (`dag/`), Kleine to-do's zelf (`mail/notion-todo.mjs`, `mail/todo-db.mjs`), concepten in DZT Mail, push, de klantkaart als geheel, de MCP-tools, het zoeken door alle modules en de sleutel voor Notion (`sleutel-notion-schrijven.mjs`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `notities.mjs` | Alle routes van notities, vragen, de foto, het todo-besluit, Voorbereiden en het klantdossier; `meetingUuid`, `voorbereidingUuid` | 330 |
| `notitie-ai.mjs` | De AI-check (`notitieRonde`), het beleid `notitietodo` en `todoNaarNotion` | 137 |
| `notitie-dossier.mjs` | De dossierronde, mailvoorstellen, push en `dossierNaarNotion` | 361 |
| `notion-notities.mjs` | De Notion-kopie van notities en de routes voor het beheer | 136 |
| `toets-notitiefoto.mjs` | Toets van de foto van een notitieblok | 29 |
| `foto_verklein.py` | Verkleint een productfoto voor de offerte; hoort niet bij deze module (zie hieronder) | 36 |
| `server.mjs` | Het inhaken van de routes, de twee achtergrondtaken, de grootte van een body, het slot op het portaal | 2411 (deel) |
| `app.js` | De schermen Notities, Notitie, Voorbereiden, het notitievenster, de dossierkaart, de kaart Notion-kopie, de offline kopie en de wachtrij | 10624 (deel) |
| `portaal/portaal.js` | De schermen Notities, Notitie en Voorbereiden in het portaal | 2827 (deel) |
| `migraties/020-notities.sql` | `notitie`, `notitie_versie`, het recht `notitie.schrijven` | 44 |
| `migraties/1004-notitie-dynamisch.sql` | `notitie.klant_id`, AI-kolommen, `notitie_vraag`, `notitie_todo`, instelling `notitietodo` | 48 |
| `migraties/1005-notitie-voorbereiding.sql` | Bron `voorbereiding` voor een vraag | 4 |
| `migraties/1006-notitie-verwerken.sql` | `notitie_mail`, kolommen voor Verwerken | 21 |
| `migraties/1007-klantdossier.sql` | `dossier_item`, `dossier_notion`, `notitie.dossier_uitkomst`, vlaggen `notitie.dossier` en `cc.push.dossier` | 42 |
| `migraties/1044-concept-voorstel.sql` | Stand `voorstel` voor `notitie_mail` | 11 |
| `migraties/1051-notitie-mailvoorstel.sql` | Vlag `notitie.mailvoorstel` | 5 |
| `migraties/1053-dossier-oppakker.sql` | `oppakker`, `werksoort`, vlag `notitie.autotodo` | 9 |
| `migraties/1150-meeting-per-dag.sql` | `notitie.meeting_dag` | 6 |
| `migraties/1280-offerte-kans-koppelen.sql` | `dossier_item.taak_op` (regels 23-26) | (deel) |

`foto_verklein.py` wordt alleen aangeroepen door `producten.mjs:215-218` (productfoto's en tekeningen voor de offerte, volgens de kop `foto_verklein.py:3-7`); hij hoort bij de module Offertes. De foto van een notitieblok verkleint in de browser (`app.js:2256`).

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:957` (`maakNotitieRoutes`), `server.mjs:974` (`maakNotionNotitieRoutes`), `server.mjs:1621` (grootte van de body), `server.mjs:1550` (alleen de eigenaar op het portaal), `server.mjs:2325-2334` (taak `notitie-dossier`), `server.mjs:2346-2350` (taak `dossier-notion`); `app.js:2015-2524` (schermen), `app.js:497-520` (venster), `app.js:2081-2093` en `app.js:3177-3180` (Notion-kopie), `app.js:5096-5329` en `app.js:6393-6408` (offline), `app.js:9036-9048` en `app.js:9157` (klantkaart); `portaal/portaal.js:2211-2422` en `portaal/portaal.js:2792-2794`; menu `app.js:246`, `dzt-schil.js:682`.

Gelezen, helemaal: `notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notion-notities.mjs`, `toets-notitiefoto.mjs`, `foto_verklein.py`, de migraties 020, 1004, 1005, 1006, 1007, 1044, 1051, 1053 en 1150.

Gelezen, deels: `server.mjs` (50-62, 260-309, 316, 376-384, 940-980, 1250-1260, 1400-1405, 1546-1552, 1621, 1716-1722, 1768, 2290-2352); `app.js` (100-135, 240-250, 380-395, 495-540, 2015-2525, 3124, 3165-3180, 5096-5330, 6385-6440, 9030-9048, 9157); `portaal/portaal.js` (2205-2422, 2792-2794); `toets.mjs` (kopregels 2290-2561); `urenmcp/mcp.mjs` (474-505, 1420-1445); `mcp.mjs` (247-268); `hulp.mjs` (33, 41-61); `mail/todo-db.mjs` (1-20); `CLAUDE.md` (536-552, 565-572, 1458-1475, 2025-2045, 2578-2588); `docs/onderzoek-offline.md` (gezocht op "notitie"); `docs/command-naar-portaal-19dec.md` (12, 34); de migraties 1056, 1058, 1060, 1210, 1280, 1351 en 1560 op de regels over notities en het dossier.

Niet gelezen: `mail/notion-todo.mjs` (`maakGesprekTodo`), `mail/concepten.mjs`, `mail/gmail-dienst.mjs`, `push.mjs` buiten de exportregels, `uren.mjs` (`projectUitTitel`), `werk/projecttaken.mjs`, `verslag/verslag.mjs`, `dag/lijst.mjs` (`vraagBeeld`), `kantoor/prijsaanvraag.mjs` buiten `losIn`, `stemnotitie/`, `wispr/`, `werk/projectnotitie.mjs`; die horen bij andere modules en staan alleen als koppeling genoemd.

## Wie mag wat

De rij rol per recht komt uit de migraties; welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `notitie.schrijven` (bij de migratie aan elke rol die toen bestond; later ook techlead) | Notities lezen, maken, wijzigen, aanvullen, terugzetten, weghalen; vragen beantwoorden en toevoegen; Voorbereiden | `notities.mjs:73`; `migraties/020-notities.sql:43`, `migraties/1560-techlead-rechten.sql:18` |
| De maker van een notitie | Alleen hij ziet een privé-notitie en zet privé of gedeeld | `notities.mjs:42`, `notities.mjs:290` |
| De eigenaar (e-mailadres gelijk aan `EIGENAAR`, namen niet overgenomen) | Foto van een notitieblok; todo-besluit; het klantdossier lezen, invullen en besluiten; de dossierronde leest alleen zijn notities | `notities.mjs:151`, `notities.mjs:168`, `notities.mjs:188`, `notities.mjs:204`, `notities.mjs:225`, `server.mjs:316`, `server.mjs:2326` |
| Het agent-account (`ik.agent`) | Ziet nooit een privé-notitie; geen foto; geen gemaskeerde geheimen | `notities.mjs:44`, `notities.mjs:151`, `notities.mjs:123` |
| `koppeling.beheer` | De Notion-kopie bekijken en de pagina voor algemene notities zetten | `notion-notities.mjs:119`, `notion-notities.mjs:127` |
| De module Notities per persoon uit | Alle rechten die met `notitie.` beginnen vallen voor die persoon weg | `hulp.mjs:52`, `hulp.mjs:59` |
| De host `portal.dztechnologies.dev` | De routes van notities staan niet in de lijst voor iedereen; daar alleen de eigenaar zelf, nooit het agent-account | `server.mjs:267`, `server.mjs:1550`; scherm `portaal/portaal.js:2792-2794` |

Iedereen met `notitie.schrijven` die een gedeelde notitie ziet, kan hem wijzigen, aanvullen, terugzetten en weghalen; er is geen controle op de maker behalve bij privé (`notities.mjs:75-79`, `notities.mjs:322-328`).

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| NOT-01 | De lijst van notities en zoeken | aan | [not-01-notities-lijst-en-zoeken.md](functionaliteiten/not-01-notities-lijst-en-zoeken.md) |
| NOT-02 | Een notitie lezen | aan | [not-02-een-notitie-lezen.md](functionaliteiten/not-02-een-notitie-lezen.md) |
| NOT-03 | Een notitie maken | aan | [not-03-een-notitie-maken.md](functionaliteiten/not-03-een-notitie-maken.md) |
| NOT-04 | Project uit de tekst herkennen | aan | [not-04-project-uit-de-tekst-herkennen.md](functionaliteiten/not-04-project-uit-de-tekst-herkennen.md) |
| NOT-05 | Een notitie wijzigen | aan | [not-05-een-notitie-wijzigen.md](functionaliteiten/not-05-een-notitie-wijzigen.md) |
| NOT-06 | Vanzelf bewaren, herstelkopie en de keuze bij een conflict | aan; per scherm verschillend | [not-06-vanzelf-bewaren-herstelkopie-en-conflict.md](functionaliteiten/not-06-vanzelf-bewaren-herstelkopie-en-conflict.md) |
| NOT-07 | Privé of gedeeld | aan | [not-07-prive-of-gedeeld.md](functionaliteiten/not-07-prive-of-gedeeld.md) |
| NOT-08 | Tekst onderaan aanvullen | aan; geen scherm | [not-08-tekst-onderaan-aanvullen.md](functionaliteiten/not-08-tekst-onderaan-aanvullen.md) |
| NOT-09 | Versies bekijken en terugzetten | aan | [not-09-versies-bekijken-en-terugzetten.md](functionaliteiten/not-09-versies-bekijken-en-terugzetten.md) |
| NOT-10 | Een notitie weghalen | aan | [not-10-een-notitie-weghalen.md](functionaliteiten/not-10-een-notitie-weghalen.md) |
| NOT-11 | Synchronisatie en de offline kopie in Command | aan in Command op `app.`; niet op het portaal | [not-11-synchronisatie-en-offline-kopie-in-command.md](functionaliteiten/not-11-synchronisatie-en-offline-kopie-in-command.md) |
| NOT-12 | De tekst als blad lezen | aan in Command | [not-12-de-tekst-als-blad-lezen.md](functionaliteiten/not-12-de-tekst-als-blad-lezen.md) |
| NOT-13 | Foto van een notitieblok | aan voor de eigenaar | [not-13-foto-van-een-notitieblok.md](functionaliteiten/not-13-foto-van-een-notitieblok.md) |
| NOT-14 | Vragen bij een notitie beantwoorden of zelf toevoegen | aan | [not-14-vragen-bij-een-notitie.md](functionaliteiten/not-14-vragen-bij-een-notitie.md) |
| NOT-15 | Voorbereiden: notities en vragen per klant | aan | [not-15-voorbereiden.md](functionaliteiten/not-15-voorbereiden.md) |
| NOT-16 | Notities op de klantkaart en het notitievenster | aan in Command | [not-16-notities-op-de-klantkaart-en-het-notitievenster.md](functionaliteiten/not-16-notities-op-de-klantkaart-en-het-notitievenster.md) |
| NOT-17 | De AI-check: vragen en todo's uit een notitie | niet aangeroepen; beleid `notitietodo` (schaduw) | [not-17-de-ai-check-vragen-en-todos.md](functionaliteiten/not-17-de-ai-check-vragen-en-todos.md) |
| NOT-18 | Een todo-voorstel uit de AI-check: Ja of Nee | aan als route; geen nieuwe todo's | [not-18-een-todo-voorstel-ja-of-nee.md](functionaliteiten/not-18-een-todo-voorstel-ja-of-nee.md) |
| NOT-19 | Het klantdossier lezen | aan | [not-19-het-klantdossier-lezen.md](functionaliteiten/not-19-het-klantdossier-lezen.md) |
| NOT-20 | Zelf iets in het dossier zetten vanuit een notitie | aan | [not-20-zelf-iets-in-het-dossier-zetten.md](functionaliteiten/not-20-zelf-iets-in-het-dossier-zetten.md) |
| NOT-21 | Een besluit op een dossierregel | aan | [not-21-een-besluit-op-een-dossierregel.md](functionaliteiten/not-21-een-besluit-op-een-dossierregel.md) |
| NOT-22 | De dossierronde: een notitie vanzelf verwerken | flag `notitie.dossier` (true) | [not-22-de-dossierronde-een-notitie-verwerken.md](functionaliteiten/not-22-de-dossierronde-een-notitie-verwerken.md) |
| NOT-23 | Todo zonder Ja | flag `notitie.autotodo` (true) | [not-23-todo-zonder-ja.md](functionaliteiten/not-23-todo-zonder-ja.md) |
| NOT-24 | Mailvoorstellen uit een notitie | flag `notitie.mailvoorstel` (false) | [not-24-mailvoorstellen-uit-een-notitie.md](functionaliteiten/not-24-mailvoorstellen-uit-een-notitie.md) |
| NOT-25 | Push na verwerking | flag `cc.push.dossier` (true) | [not-25-push-na-verwerking.md](functionaliteiten/not-25-push-na-verwerking.md) |
| NOT-26 | Stappen op Ja naar een projecttaak of Kleine to-do's | aan | [not-26-stappen-naar-projecttaak-of-kleine-todos.md](functionaliteiten/not-26-stappen-naar-projecttaak-of-kleine-todos.md) |
| NOT-27 | De dossierpagina per klant in Notion | niet aangeroepen | [not-27-de-dossierpagina-per-klant-in-notion.md](functionaliteiten/not-27-de-dossierpagina-per-klant-in-notion.md) |
| NOT-28 | De Notion-kopie van notities | niet aangeroepen | [not-28-de-notion-kopie-van-notities.md](functionaliteiten/not-28-de-notion-kopie-van-notities.md) |
| NOT-29 | De Notion-kopie beheren | aan als scherm en route | [not-29-de-notion-kopie-beheren.md](functionaliteiten/not-29-de-notion-kopie-beheren.md) |
| NOT-30 | Vaste uuid voor de notitie bij een meeting en de voorbereiding | aan; voor andere modules | [not-30-vaste-uuid-voor-meeting-en-voorbereiding.md](functionaliteiten/not-30-vaste-uuid-voor-meeting-en-voorbereiding.md) |

"Niet aangeroepen" betekent: de code staat in de module, maar er is in `server.mjs` en de andere `.mjs`- en `.js`-bestanden geen aanroep buiten de toetsen gevonden.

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

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `foto_verklein.py` | `offertes` | 0 | 2 |
