# Module: Zoeken en inbox

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module heeft drie onderdelen. Zoeken laat een gebruiker met één zoekveld door de tabellen van alle modules zoeken, binnen zijn eigen rechten; in Command is dat een venster achter de zoekknop, Ctrl+K of `/`. De inbox is het belletje rechtsboven in elke app: per persoon een lijst van wat er nieuw is (een taak of ticket op zijn naam, een opmerking, een vermelding met @naam en meldingen uit andere modules), met lezen, op gelezen zetten, wegvegen en reageren. De eigen todo's zijn een privélijst per persoon op Home in het portaal, waarvan een todo aan een project te hangen is.

## Afbakening en bestanden

Erbij: de route `GET /api/zoek` met de bronnen en hun rechten; het zoekvenster van Command; de tabel `inbox`, de databasefuncties `inbox_meld`, `inbox_genoemd` en de triggers uit de migraties 1080, 1105, 1201, 1222, 1224 en 1254; de routes `GET` en `POST /api/inbox`; het belletje en zijn venster (`inbox/inbox.js`) met Berichten, reageren, Wat is er nieuw en de aantallen voor Werkvelden; de achtergrondtaak `inbox-fases`; de tabel `eigen_todo` en de vijf routes van `/api/eigentodo`.

Niet erbij (zie [koppelingen](koppelingen.md)): het zoekvenster van het portaal met Vraag DZT en + Ticket maken (module schil, `dzt-schil.js`); het zoekveld van Service (`werk/scherm.js`); de MCP-tool `dzt_zoeken` (module uren-mcp); het zoeken in de maillijst (module mail-kern); de meldingen die andere modules zelf maken (chat, triage, escalatie, feedback, marketing, ontvangst, licenties, verlof, werknemers, beveiliging, rinkel, webaanvragen); de push bij een ticket op je naam (`werk/push.mjs`); de routes van de release notes (`releases/`); Home zelf met het Postvak (module home); de sloten per host en rol in `server.mjs` (module server); de stijl van het belletje in `dzt-app.css` (module schil).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `zoek/zoek.mjs` | De route `GET /api/zoek`, de zoekvraag, de bronnen met hun query en rechten, de rem per gebruiker | 226 |
| `zoek/scherm.js` | Het zoekvenster van Command | 72 |
| `zoek/toets.mjs` | Toets van zoeken | 197 |
| `inbox/routes.mjs` | De routes `GET` en `POST /api/inbox` | 70 |
| `inbox/inbox.js` | Het belletje, het venster, Berichten, reageren, Wat is er nieuw, de titel voor Werkvelden | 431 |
| `inbox/toets.mjs` | Toets van de inbox en de triggers | 290 |
| `eigentodo/routes.mjs` | De vijf routes van de eigen todo's | 72 |
| `eigentodo/toets.mjs` | Toets van de eigen todo's | 77 |
| `server.mjs` | Inhaken van de drie routefabrieken, de statische paden, `dzt.ik`, de taak `inbox-fases`, de namen in de sloten | 2411 (deel) |
| `migraties/1058-zoeken.sql`, `1060-zoeken-accenten.sql`, `1356-mail-zoeken-hele-tekst.sql` | De indexen voor zoeken en `zoek_unaccent` | 18, 33 en 4 |
| `migraties/1080-inbox.sql`, `1105-inbox-breed.sql`, `1195-inbox-weg.sql`, `1201-uren-opmerking.sql`, `1222-mijn-gesprek.sql`, `1224-noemen-begin.sql`, `1254-inbox-taak-open.sql` | De tabel `inbox`, de functies en de triggers | 98, 118, 5, 12, 60, 11 en 38 |
| `migraties/1130-eigen-todo.sql` | De tabel `eigen_todo` | 17 |
| `index.html` | De zoekknoppen, het venster en de stijl van het zoekvenster in Command | 1888 (deel) |
| `portaal/portaal.js` | Het paneel Mijn todo's en het gebruik van de haken van de inbox op Home | 2827 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:126-127` en `server.mjs:201` (import), `server.mjs:1023`, `server.mjs:1027` en `server.mjs:1080` (routes), `server.mjs:1193` en `server.mjs:1200` (de paden `/inbox.js` en `/zoek-scherm.js`), `server.mjs:1116` (`/api/inbox` zonder bon), `server.mjs:1152` (`dzt.ik` voor de triggers), `server.mjs:2219` (de taak `inbox-fases`), `server.mjs:233`, `239`, `250`, `256`, `267`, `327-328` (de namen `inbox`, `zoek` en `eigentodo` in de sloten); `index.html:1751-1768`, `1853`, `1861`, `1871`, `1875`, `1887`; `app.js:152` en `app.js:5088`; `portaal/portaal.js:12`, `262`, `402-406`, `448-454`, `785`, `970-1016`. In `werk/scherm.js` en `dzt-schil.js` staat geen scherm van deze module; zij gebruiken alleen de route van zoeken en de haken van de inbox.

Gelezen, helemaal: `zoek/zoek.mjs`, `zoek/scherm.js`, `inbox/routes.mjs`, `inbox/inbox.js`, `eigentodo/routes.mjs`, `migraties/1058-zoeken.sql`, `1060-zoeken-accenten.sql`, `1080-inbox.sql`, `1105-inbox-breed.sql`, `1130-eigen-todo.sql`, `1161-feedback-inbox.sql`, `1195-inbox-weg.sql`, `1201-uren-opmerking.sql`, `1222-mijn-gesprek.sql`, `1224-noemen-begin.sql`, `1254-inbox-taak-open.sql`. Gelezen, deels: `server.mjs` (regels 228-270, 318-346, 1112-1185, 1616-1624, 2214-2221 en de zoekresultaten op de namen van de module), `migraties/1225-webaanvraag.sql` (20-32), `migraties/1356-mail-zoeken-hele-tekst.sql` (3-4), `migraties/1650-autovacuum-drukke-tabellen.sql` (1-16), `dzt-schil.js` (1070-1284 en zoekresultaten), `portaal/portaal.js` (de regels hierboven), `werk/scherm.js` (640-662), `hulp.mjs` (8-15), de drie toetsbestanden (de koppen van de blokken en `zoek/toets.mjs:8-19`, `171-179`), `CLAUDE.md` (de regels en secties in [herkomst](herkomst.md) en [verschillen](verschillen-documentatie-en-code.md)), `docs/handboek/moduleoverzicht.md` (47-54). Niet gelezen: de migraties van andere modules die de lijst van soorten uitbreiden of eigen meldingen maken (alleen de regel met de naam), de code van andere modules die `inbox_meld` aanroept (alleen de regel van de aanroep), `dzt-app.css` (alleen de regels 425-432 en 490-494 via zoeken) en de rest van `app.js`.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Elk account behalve de agent en de rollen `partner`, `marketing` en `klant` | Zoeken | `zoek/zoek.mjs:215` |
| Rol niet `stagiair` | De bronnen klanten, projecten en rapporten; met de rechten hieronder ook notities, offertes, facturen, mail en concepten | `zoek/zoek.mjs:174`, `zoek/zoek.mjs:78-161` |
| `werk.gebruiken` (met de flag `werk`) | Alle projecttaken en tickets vinden, ook via de naam van project of klant | `zoek/zoek.mjs:177-178`, `zoek/zoek.mjs:92-114` |
| `werk.eigen` (met de flag `werk`) | Alleen projecttaken en tickets op de eigen naam vinden | `zoek/zoek.mjs:102`, `zoek/zoek.mjs:113` |
| `notitie.schrijven` | Notities vinden (privé alleen de eigen) | `zoek/zoek.mjs:115-120` |
| `cc.eigenaar` met het e-mailadres van de eigenaar | Het klantdossier doorzoeken; als privé gewogen mail en vertrouwelijke rapporten vinden | `zoek/zoek.mjs:175`, `zoek/zoek.mjs:121`, `zoek/zoek.mjs:149`, `zoek/zoek.mjs:164-165` |
| `offerte.lezen`, `factuur.lezen` | Offertes en facturen vinden | `zoek/zoek.mjs:127`, `zoek/zoek.mjs:131` |
| `mail.gebruiken` met een rij in `mailbox_grants` | Mail vinden in de eigen mailbox; eigen concepten met de rol `editor` | `zoek/zoek.mjs:138-157` |
| Iedereen die mag zoeken (met de flags `learning` en `learning.kennis`) | De kennisbank doorzoeken | `zoek/zoek.mjs:158`, `zoek/zoek.mjs:179` |
| Elk aangemeld account behalve de agent | De eigen inbox lezen, op gelezen zetten, wegvegen en terugzetten | `inbox/routes.mjs:8` |
| Een actief account dat niet de rol `agent` of `klant` heeft | Meldingen ontvangen | `migraties/1222-mijn-gesprek.sql:22` |
| De eigen kring (niet de agent, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`) | De eigen todo's lezen, toevoegen, wijzigen en weghalen | `eigentodo/routes.mjs:22`, `hulp.mjs:13-14` |
| De eigen kring met `werk.gebruiken` (en de flag `werk`) | Een todo aan een project hangen | `eigentodo/routes.mjs:55` |

## Functionaliteiten

De 36 functionaliteiten staan in drie groepen: [zoeken](functionaliteiten/zoeken/), [inbox](functionaliteiten/inbox/) en [eigen todo's](functionaliteiten/eigen-todos/).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ZOE-01 | Zoeken door alle modules | aan | [zoe-01](functionaliteiten/zoeken/zoe-01-zoeken-door-alle-modules.md) |
| ZOE-02 | De zoekvraag: woorden, prefix, accenten en leestekens | aan | [zoe-02](functionaliteiten/zoeken/zoe-02-de-zoekvraag-woorden-prefix-en-accenten.md) |
| ZOE-03 | Rechten per bron | aan; projecttaken en tickets achter de flag `werk`, de kennisbank achter `learning` en `learning.kennis` | [zoe-03](functionaliteiten/zoeken/zoe-03-rechten-per-bron.md) |
| ZOE-04 | Filteren op één module | aan | [zoe-04](functionaliteiten/zoeken/zoe-04-filteren-op-een-module.md) |
| ZOE-05 | Zoeken buiten Command: de teamstand | aan | [zoe-05](functionaliteiten/zoeken/zoe-05-zoeken-buiten-command-de-teamstand.md) |
| ZOE-06 | De bronnen en wat per bron gevonden wordt | aan | [zoe-06](functionaliteiten/zoeken/zoe-06-de-bronnen-en-wat-per-bron-gevonden-wordt.md) |
| ZOE-07 | Klant en project met dezelfde naam als één treffer | aan | [zoe-07](functionaliteiten/zoeken/zoe-07-klant-en-project-met-dezelfde-naam.md) |
| ZOE-08 | De rem op zoekopdrachten per gebruiker | aan | [zoe-08](functionaliteiten/zoeken/zoe-08-de-rem-op-zoekopdrachten.md) |
| ZOE-09 | Het zoekvenster in Command | aan in Command; binnen het portaal verborgen | [zoe-09](functionaliteiten/zoeken/zoe-09-het-zoekvenster-in-command.md) |
| ZOE-10 | De eigen inbox lezen | aan | [zoe-10](functionaliteiten/inbox/zoe-10-de-eigen-inbox-lezen.md) |
| ZOE-11 | Een melding of alles op gelezen zetten | aan | [zoe-11](functionaliteiten/inbox/zoe-11-een-melding-of-alles-op-gelezen-zetten.md) |
| ZOE-12 | Een melding wegvegen en terugzetten | aan | [zoe-12](functionaliteiten/inbox/zoe-12-een-melding-wegvegen-en-terugzetten.md) |
| ZOE-13 | Alles weg en Ongedaan | aan | [zoe-13](functionaliteiten/inbox/zoe-13-alles-weg-en-ongedaan.md) |
| ZOE-14 | Oude regels opruimen na 30 dagen | aan | [zoe-14](functionaliteiten/inbox/zoe-14-oude-regels-opruimen-na-30-dagen.md) |
| ZOE-15 | Een melding maken: de functie `inbox_meld` | aan | [zoe-15](functionaliteiten/inbox/zoe-15-een-melding-maken-inbox-meld.md) |
| ZOE-16 | Een collega noemen met @voornaam | aan | [zoe-16](functionaliteiten/inbox/zoe-16-een-collega-noemen-met-voornaam.md) |
| ZOE-17 | Melding bij een taak of ticket op je naam | aan | [zoe-17](functionaliteiten/inbox/zoe-17-melding-bij-een-taak-of-ticket-op-je-naam.md) |
| ZOE-18 | Melding bij een opmerking of bericht | aan | [zoe-18](functionaliteiten/inbox/zoe-18-melding-bij-een-opmerking-of-bericht.md) |
| ZOE-19 | Meldingen uit Uren, Learning en Projecten (migratie 1105) | aan | [zoe-19](functionaliteiten/inbox/zoe-19-meldingen-uit-uren-learning-en-projecten.md) |
| ZOE-20 | Melding bij een fase over de streefdatum | aan (taak `inbox-fases`) | [zoe-20](functionaliteiten/inbox/zoe-20-melding-bij-een-fase-over-de-streefdatum.md) |
| ZOE-21 | Het belletje met teller in elke app | aan | [zoe-21](functionaliteiten/inbox/zoe-21-het-belletje-met-teller.md) |
| ZOE-22 | Het venster Inbox: de lijst van meldingen | aan | [zoe-22](functionaliteiten/inbox/zoe-22-het-venster-inbox.md) |
| ZOE-23 | Een melding openen in zijn module | aan | [zoe-23](functionaliteiten/inbox/zoe-23-een-melding-openen-in-zijn-module.md) |
| ZOE-24 | Berichten: tabbladen Chat en Notificaties en filters per groep | aan voor wie het chat-icoon heeft | [zoe-24](functionaliteiten/inbox/zoe-24-berichten-tabbladen-chat-en-notificaties.md) |
| ZOE-25 | Chatgesprekken en e-mail in het venster | aan; e-mail alleen met een eigen mailbox | [zoe-25](functionaliteiten/inbox/zoe-25-chat-en-e-mail-in-het-venster.md) |
| ZOE-26 | Reageren vanuit een melding | aan | [zoe-26](functionaliteiten/inbox/zoe-26-reageren-vanuit-een-melding.md) |
| ZOE-27 | Een post akkoord geven vanuit het belletje | aan | [zoe-27](functionaliteiten/inbox/zoe-27-een-post-akkoord-geven-vanuit-het-belletje.md) |
| ZOE-28 | Wat is er nieuw: de release notes bij het openen van een app | aan | [zoe-28](functionaliteiten/inbox/zoe-28-wat-is-er-nieuw.md) |
| ZOE-29 | Aantallen in de titel van de pagina voor DZT Werkvelden | aan voor een venster met `?werkvelden` | [zoe-29](functionaliteiten/inbox/zoe-29-aantallen-in-de-titel-voor-werkvelden.md) |
| ZOE-30 | Haken voor Home: Postvak en Nieuw op je naam | aan | [zoe-30](functionaliteiten/inbox/zoe-30-haken-voor-home-postvak-en-nieuw-op-je-naam.md) |
| ZOE-31 | De eigen todo's lezen | aan | [zoe-31](functionaliteiten/eigen-todos/zoe-31-eigen-todos-lezen.md) |
| ZOE-32 | Een todo toevoegen | aan | [zoe-32](functionaliteiten/eigen-todos/zoe-32-een-todo-toevoegen.md) |
| ZOE-33 | Een todo wijzigen, afvinken en terugzetten | aan | [zoe-33](functionaliteiten/eigen-todos/zoe-33-een-todo-wijzigen-afvinken-en-terugzetten.md) |
| ZOE-34 | Een todo weghalen | aan | [zoe-34](functionaliteiten/eigen-todos/zoe-34-een-todo-weghalen.md) |
| ZOE-35 | Een todo aan een project hangen | achter de flag `werk` (beginwaarde uit) en het recht `werk.gebruiken` | [zoe-35](functionaliteiten/eigen-todos/zoe-35-een-todo-aan-een-project-hangen.md) |
| ZOE-36 | Het paneel Mijn todo's op Home | aan | [zoe-36](functionaliteiten/eigen-todos/zoe-36-het-paneel-mijn-todos-op-home.md) |

Routes van de bronbestanden en waar ze staan: `GET /api/zoek` (ZOE-01 tot en met ZOE-08), `GET /api/inbox` (ZOE-10), `POST /api/inbox` (ZOE-11 tot en met ZOE-14), `GET /api/eigentodo` (ZOE-31), `POST /api/eigentodo` (ZOE-32), `PUT /api/eigentodo/:id` (ZOE-33), `DELETE /api/eigentodo/:id` (ZOE-34), `POST /api/eigentodo/:id/project` (ZOE-35).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Regels en grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |
