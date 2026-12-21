# Module: Assistent en gesprek

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de
hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module verbindt het portaal met assistenten. Ze bestaat uit vier delen: de assistent-API voor de app van DZT OS (`/api/assistant/v1`: sessies met demo-antwoorden, voorstellen en een briefing met echte gegevens); het scherm-kanaal, waarmee een gesprek met Claude een vast bouwblok in de open Command-app van de eigenaar zet en notities van het gesprek vastlegt; de twee MCP-koppelingen voor Claude (lokaal via stdio en op afstand via HTTP met een eigen agent-account) met hun tools; en Vraag DZT, de vraagfunctie voor het team in het zoekvenster en op het ticketscherm, eerst met regels en de eigen index en pas op een tik met AI. Daarbij hoort ook de oudere Vraag DZT van oktober op Je dag (`kantoor/vraag.mjs`), die sinds migratie 1344 uit staat.

## Afbakening en bestanden

Erbij: alles in `assistent/`, `scherm/` en `vraagdzt/`, de koppelingen `mcp.mjs`, `mcp-http.mjs` en `mcp-tools.mjs`, het beheerscript `scripts/vraag.mjs` (sinds de indeling van 21 december 2026; het bedient de oudere Vraag DZT); de oudere Vraag DZT zelf in `kantoor/vraag.mjs` met het tekstbestand `kantoor/dzt-voor-het-team.md` (sinds het besluit van 21 december 2026, zie onder); daarbij de delen van gedeelde bestanden die deze onderdelen aansluiten of tonen.

Niet erbij (zie [koppelingen](koppelingen.md)): de routes die de tools aanroepen (uren, offertes, klanten, mail, todo's, orders, notities, privé, HR, chat), de team-MCP (`urenmcp/`, module uren-mcp), het toetsbestand `kantoor/toets-vraag.mjs` van de oudere Vraag DZT, de woordtoets `kantoor/zoekvraag.mjs` en de modelaanroep `vraagClaudeStroom` in `kantoor/motor.mjs` (module kantoor-motor), het privacyfilter, de zoekfunctie, de JWT-keuring in `access.mjs` en Vraag de kennisbank in Learning.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `assistent/api.mjs` | De assistent-API: keuring, sessies, berichten met fixtures, voorstellen, limieten, foutvorm | 200 |
| `assistent/briefing.mjs` | De briefing en de agenda: lezers, samenstellen, demo | 229 |
| `assistent/demo-fixtures.json` | De vaste demo-antwoorden | 135 |
| `assistent/.env.example` | Namen van de instellingen (waarden niet overgenomen) | 7 |
| `assistent/toets.mjs` | Toets van de API | 180 |
| `assistent/toets-briefing.mjs` | Toets van de briefing | 165 |
| `scherm/kern.mjs` | De vaste bloklijst, de keuring, de privé-toets, de tekstregel | 63 |
| `scherm/routes.mjs` | De stroom, `POST /api/scherm`, `GET /api/project`, de gespreksnotities | 174 |
| `scherm/toets.mjs` | Toets van het scherm, de gesprekstools, het agent-slot en de koppeling op afstand | 356 |
| `vraagdzt/vraag.mjs` | De routes van Vraag DZT en het commando voor de schakelaar en de meting | 249 |
| `vraagdzt/boom.mjs` | De keuring van een beslisboom | 60 |
| `vraagdzt/toets.mjs` | Toets van Vraag DZT | 164 |
| `scripts/vraag.mjs` | Beheerscript van de oudere Vraag DZT: `vraag_team` zetten en de laatste vragen lijsten | 15 |
| `kantoor/vraag.mjs` | De oudere Vraag DZT van oktober: `GET` en `POST /api/vraag`, de context per rol, de sloten en het schaduwantwoord | 190 |
| `kantoor/dzt-voor-het-team.md` | Tekstbestand dat de oudere Vraag DZT in de context meeneemt als de eerste regel `goedgekeurd: ja` zegt; inhoud niet overgenomen | 37 |
| `migraties/1016-vraag.sql` | De tabel `vraag` en de beginstand van `vraag_team` | 26 |
| `mcp.mjs` | De lokale koppeling (stdio) met eigen tools | 276 |
| `mcp-http.mjs` | De koppeling op afstand (Streamable HTTP) | 83 |
| `mcp-tools.mjs` | De gesprekstools en de tools die alleen lokaal bestaan | 708 |
| `migraties/951-scherm.sql` | `gespreknotitie`, het agent-account en de rol `agent` | 25 |
| `migraties/1344-vraagdzt.sql` | `vraagdzt_vraag`, `kennis_item.regel_aan`, de duim, de schakelaar, de zaairegels | 202 |
| `server.mjs` | Imports, `AGENT_ROUTES` en het agent-account, `PORTAAL_PAD`, het aanmaken en doorsturen van de assistent-API, de stroom, het aansluiten van de briefing, `/api/ik`; de oudere Vraag DZT aanmaken en aanbieden (`:122`, `:643-646`, `:1020`) en zonder bon (`:1116`) | 2411 (deel) |
| `app.js` | Het scherm-kanaal in Command: stroom, pil, `#scherm` en `BLOK_TEKEN`; de oudere Vraag DZT op Je dag en Team (`:1315`, `:1418-1430`, `:1518`, `:1577-1583`) en niet op het toestel (`:5092`) | 10624 (deel) |
| `dzt-schil.js` | Vraag DZT in het zoekvenster | 1428 (deel) |
| `werk/scherm.js` | Wat we al weten, de speler en de duim op het ticketscherm | 5067 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:16-17`, `server.mjs:83`, `server.mjs:151`, `server.mjs:267`, `server.mjs:328`, `server.mjs:367-393`, `server.mjs:410-424`, `server.mjs:488-495`, `server.mjs:638`, `server.mjs:655`, `server.mjs:1054`, `server.mjs:1316`, `server.mjs:1541-1542`, `server.mjs:1590-1591`, `server.mjs:1665-1670`, `server.mjs:1751-1752`, `server.mjs:1768`, `server.mjs:122`, `server.mjs:643-646`, `server.mjs:1020`, `server.mjs:1116`; `app.js:368`, `app.js:1315`, `app.js:1418-1430`, `app.js:1518`, `app.js:1577-1583`, `app.js:5092`, `app.js:3124`, `app.js:3915-4077`, `app.js:6492`; `dzt-schil.js:714-717`, `dzt-schil.js:1133-1251`; `werk/scherm.js:1046`, `werk/scherm.js:1266-1305`.

Gelezen, helemaal: `assistent/api.mjs`, `assistent/briefing.mjs`, `scherm/kern.mjs`, `scherm/routes.mjs`, `vraagdzt/vraag.mjs`, `vraagdzt/boom.mjs`, `mcp.mjs`, `mcp-http.mjs`, `mcp-tools.mjs`, `migraties/951-scherm.sql`, `migraties/1344-vraagdzt.sql`, `docs/dzt-os-api-status.md`, `scripts/vraag.mjs`, `migraties/1016-vraag.sql`; `kantoor/vraag.mjs` en `kantoor/dzt-voor-het-team.md` (21 december 2026, voor ASS-50).

Gelezen, deels: `server.mjs` (16-17, 267, 328, 365-395, 488-500, 636-660, 1050-1056, 1310-1318, 1538-1545, 1586-1593, 1655-1672, 1751-1768 en wat zoeken op de namen van deze module opleverde); `app.js` (3910-4100, 6488-6493, 3124, 368); `dzt-schil.js` (714-717, 1130-1251); `werk/scherm.js` (1262-1320); `assistent/demo-fixtures.json` (rollen, trefwoorden en klassen); de toetsbestanden (koppen van de blokken, `scherm/toets.mjs:301-353`, `vraagdzt/toets.mjs:95-160`); `voorstel-toets.mjs` (130-160); `CLAUDE.md` (189-192, 1700-1720, 1937-1966, 3895-3900); `zoek/zoek.mjs` (170-179); `hulp.mjs` (10-15); `learning/kennis.mjs` (16, 169, 209, 233); `package.json` (scripts); `kantoor/toets-vraag.mjs` (1-15, 55-70); `kantoor/motor.mjs` (81-106); `fit/routes.mjs` (17); `learning/route.mjs` (24); `app.js` (1305-1318, 1410-1430, 1499-1520, 1577-1583, 5088-5094) en `server.mjs` (640-646, 1020, 1116) voor ASS-50; `db.mjs` (1-40).

Niet gelezen: zie [open vragen](open-vragen.md), onderdeel Niet onderzocht.

Achtergrondtaken: deze module heeft geen ronde met `elke(...)` en geen geplande taak; daarom geen bestand `achtergrondtaken.md`. Wat wel periodiek loopt is per verbinding: de hartslag van de stroom elke 25 s (`scherm/routes.mjs:49`).

Offline en toestellen: de module bewaart niets op het toestel en heeft geen wachtrij; daarom geen bestand `offline-en-toestellen.md` (zie [flags-en-instellingen](flags-en-instellingen.md), onderdeel Op het toestel).

## Wie mag wat

De rol per recht komt uit de migraties en de code. Welke rechten een rol in productie heeft is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Een adres op de allowlist van de assistent-API (standaard alleen de eigenaar) | Sessies, berichten, voorstellen, briefing en agenda in `/api/assistant/v1` | `assistent/api.mjs:178`, `assistent/api.mjs:194-197` |
| De eigenaar (`cc.eigenaar` en het e-mailadres van de eigenaar) | De stroom, `POST /api/scherm`, `GET /api/project`, de gespreksnotities; de agenda in de briefing; de lokale koppeling met alle tools | `scherm/routes.mjs:30`, `server.mjs:1667`, `mcp.mjs:2-3`, `mcp.mjs:274` |
| Het agent-account (`AGENT`, adres in `server.mjs:375`, rol `agent`, rechten `cc.eigenaar` en `mail.gebruiken`) | Alleen de routes in `AGENT_ROUTES`, namens de eigenaar; nooit de stroom, nooit de blokken `groei`, `leren`, `financien`, nooit Vraag DZT | `server.mjs:375-393`, `scherm/routes.mjs:38`, `scherm/routes.mjs:76`, `hulp.mjs:13-14` |
| Het e-mailadres van de eigenaar in een Access-JWT met de AUD van de koppeling | De koppeling op afstand gebruiken | `mcp-http.mjs:44` |
| De kring (geen agent, finance, partner, marketing, klant, kantoorscherm) bij stand `team`; alleen de eigenaar bij stand `eigenaar` | Vraag DZT: vragen, de vraag aan de assistent, de duim, een boom openen, Wat we al weten | `vraagdzt/vraag.mjs:63-67`, `vraagdzt/vraag.mjs:70` |
| `werk.gebruiken` | In Vraag DZT de project-, offerte-, kabel- en productkaarten en de eerdere tickets bij Wat we al weten | `vraagdzt/vraag.mjs:85`, `vraagdzt/vraag.mjs:218` |
| De eigenaar of de rol `techlead` (niet het agent-account) | Regels in de schaduw zien, een regel aanzetten of terugzetten, regels en meting lezen | `vraagdzt/vraag.mjs:61`, `vraagdzt/vraag.mjs:120-121`, `vraagdzt/vraag.mjs:163`, `vraagdzt/vraag.mjs:179` |
| Alleen de eigenaar | De open vragen van collega's lezen; de schakelaar `vraagdzt` zetten (commando met de databaserol van de eigenaar) | `vraagdzt/vraag.mjs:172-173`, `vraagdzt/vraag.mjs:235-242` |
| Wie de vraag stelde | De vraag naar de assistent sturen; een duim geven | `vraagdzt/vraag.mjs:133`, `vraagdzt/vraag.mjs:156-157` |
| Wie `npm run vraag` op de pc draait (databaserol van de eigenaar, geen eigen controle op de persoon) | `vraag_team` van de oudere Vraag DZT zetten en de laatste vragen lijsten (ASS-49) | `scripts/vraag.mjs:7`, `db.mjs:20` |
| Iedere gebruiker behalve het agent-account | De oudere Vraag DZT: `GET` en `POST /api/vraag`, alleen als `vraag_team` op `schaduw` of `aan` staat (staat sinds 1344 op `uit`) (ASS-50) | `kantoor/vraag.mjs:110`, `migraties/1344-vraagdzt.sql:35` |
| `cc.eigenaar` en het e-mailadres van de eigenaar | De oudere Vraag DZT: met `?alle=1` de laatste vijftig vragen van iedereen (ASS-50) | `kantoor/vraag.mjs:153-157`, `fit/routes.mjs:17` |
| De rol stagiair op `app.` | Vragen, de vraag aan de assistent, de duim en een boom openen; een ticketkaart en Wat we al weten alleen voor het eigen ticket | `server.mjs:328`, `vraagdzt/vraag.mjs:80`, `vraagdzt/vraag.mjs:206` |

## Functionaliteiten

50 functionaliteiten, in vijf groepen. Eén bestand per functionaliteit.

### DZT OS: de assistent-API (`functionaliteiten/dzt-os/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ASS-01 | De gezondheid van de assistent-API | aan | [ass-01-de-gezondheid-van-de-assistent-api.md](functionaliteiten/dzt-os/ass-01-de-gezondheid-van-de-assistent-api.md) |
| ASS-02 | Toegang tot de assistent-API: Access, allowlist en herkomst | aan | [ass-02-toegang-tot-de-assistent-api.md](functionaliteiten/dzt-os/ass-02-toegang-tot-de-assistent-api.md) |
| ASS-03 | Een sessie openen en sluiten | aan; demomodus | [ass-03-een-sessie-openen-en-sluiten.md](functionaliteiten/dzt-os/ass-03-een-sessie-openen-en-sluiten.md) |
| ASS-04 | Een bericht sturen en een demo-antwoord krijgen | aan; alleen demo-antwoorden | [ass-04-een-bericht-sturen-en-een-demo-antwoord-krijgen.md](functionaliteiten/dzt-os/ass-04-een-bericht-sturen-en-een-demo-antwoord-krijgen.md) |
| ASS-05 | Een voorstel bevestigen of annuleren | aan; demo, niets naar buiten | [ass-05-een-voorstel-bevestigen-of-annuleren.md](functionaliteiten/dzt-os/ass-05-een-voorstel-bevestigen-of-annuleren.md) |
| ASS-06 | De briefing lezen | aan | [ass-06-de-briefing-lezen.md](functionaliteiten/dzt-os/ass-06-de-briefing-lezen.md) |
| ASS-07 | De agenda van vandaag lezen | aan; alleen voor de eigenaar | [ass-07-de-agenda-van-vandaag-lezen.md](functionaliteiten/dzt-os/ass-07-de-agenda-van-vandaag-lezen.md) |

### Het scherm-kanaal en de gespreksnotities (`functionaliteiten/scherm-kanaal/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ASS-08 | De open stroom naar Command | aan; alleen de eigenaar | [ass-08-de-open-stroom-naar-command.md](functionaliteiten/scherm-kanaal/ass-08-de-open-stroom-naar-command.md) |
| ASS-09 | Een bouwblok op het scherm zetten | aan | [ass-09-een-bouwblok-op-het-scherm-zetten.md](functionaliteiten/scherm-kanaal/ass-09-een-bouwblok-op-het-scherm-zetten.md) |
| ASS-10 | Het blok tonen in Command: navigeren, de pil en Terug | aan | [ass-10-het-blok-tonen-in-command.md](functionaliteiten/scherm-kanaal/ass-10-het-blok-tonen-in-command.md) |
| ASS-11 | De blokken zonder eigen scherm | aan | [ass-11-de-blokken-zonder-eigen-scherm.md](functionaliteiten/scherm-kanaal/ass-11-de-blokken-zonder-eigen-scherm.md) |
| ASS-12 | De status van een klant, offerte of mailgesprek | aan | [ass-12-de-status-van-een-klant-offerte-of-mailgesprek.md](functionaliteiten/scherm-kanaal/ass-12-de-status-van-een-klant-offerte-of-mailgesprek.md) |
| ASS-13 | Een gespreksnotitie vastleggen | aan | [ass-13-een-gespreksnotitie-vastleggen.md](functionaliteiten/scherm-kanaal/ass-13-een-gespreksnotitie-vastleggen.md) |
| ASS-14 | De gespreksnotities van vandaag lezen | aan | [ass-14-de-gespreksnotities-van-vandaag-lezen.md](functionaliteiten/scherm-kanaal/ass-14-de-gespreksnotities-van-vandaag-lezen.md) |

### De koppelingen met Claude (`functionaliteiten/koppeling/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ASS-15 | De lokale koppeling voor Claude (stdio) | aan als hij bij Claude Code is aangemeld | [ass-15-de-lokale-koppeling-voor-claude.md](functionaliteiten/koppeling/ass-15-de-lokale-koppeling-voor-claude.md) |
| ASS-16 | De koppeling op afstand (Streamable HTTP) | gebouwd, niet als dienst (commentaar); zonder `mcp.aud` alles 503 | [ass-16-de-koppeling-op-afstand.md](functionaliteiten/koppeling/ass-16-de-koppeling-op-afstand.md) |
| ASS-17 | Het agent-account en zijn routes | account begint inactief (`gebruiker.actief`, false) | [ass-17-het-agent-account-en-zijn-routes.md](functionaliteiten/koppeling/ass-17-het-agent-account-en-zijn-routes.md) |
| ASS-18 | Uren via de lokale koppeling | aan, alleen lokaal | [ass-18-uren-via-de-lokale-koppeling.md](functionaliteiten/koppeling/ass-18-uren-via-de-lokale-koppeling.md) |
| ASS-19 | Een conceptofferte opstellen en producten lezen | aan, alleen lokaal | [ass-19-een-conceptofferte-opstellen-en-producten-lezen.md](functionaliteiten/koppeling/ass-19-een-conceptofferte-opstellen-en-producten-lezen.md) |
| ASS-20 | Een offerte-PDF importeren in twee stappen | aan, alleen lokaal | [ass-20-een-offerte-pdf-importeren-in-twee-stappen.md](functionaliteiten/koppeling/ass-20-een-offerte-pdf-importeren-in-twee-stappen.md) |
| ASS-21 | Een rapport-PDF op de klantkaart zetten | aan, alleen lokaal | [ass-21-een-rapport-pdf-op-de-klantkaart-zetten.md](functionaliteiten/koppeling/ass-21-een-rapport-pdf-op-de-klantkaart-zetten.md) |
| ASS-22 | Notities zoeken en schrijven | aan, alleen lokaal | [ass-22-notities-zoeken-en-schrijven.md](functionaliteiten/koppeling/ass-22-notities-zoeken-en-schrijven.md) |

### De gesprekstools (`functionaliteiten/gesprekstools/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ASS-23 | Command een blok laten tonen (scherm_toon) | aan | [ass-23-command-een-blok-laten-tonen.md](functionaliteiten/gesprekstools/ass-23-command-een-blok-laten-tonen.md) |
| ASS-24 | De dag, Open en het dashboard lezen | aan | [ass-24-de-dag-open-en-het-dashboard-lezen.md](functionaliteiten/gesprekstools/ass-24-de-dag-open-en-het-dashboard-lezen.md) |
| ASS-25 | Concepten lezen | aan | [ass-25-concepten-lezen.md](functionaliteiten/gesprekstools/ass-25-concepten-lezen.md) |
| ASS-26 | Een antwoordconcept in Gmail zetten (concept_maken) | aan; rapport alleen lokaal | [ass-26-een-antwoordconcept-in-gmail-zetten.md](functionaliteiten/gesprekstools/ass-26-een-antwoordconcept-in-gmail-zetten.md) |
| ASS-27 | Een concept of voorstel aanpassen | aan | [ass-27-een-concept-of-voorstel-aanpassen.md](functionaliteiten/gesprekstools/ass-27-een-concept-of-voorstel-aanpassen.md) |
| ASS-28 | Een todo maken of ongedaan maken | aan | [ass-28-een-todo-maken-of-ongedaan-maken.md](functionaliteiten/gesprekstools/ass-28-een-todo-maken-of-ongedaan-maken.md) |
| ASS-29 | Todo's lezen en op status zetten | aan | [ass-29-todos-lezen-en-op-status-zetten.md](functionaliteiten/gesprekstools/ass-29-todos-lezen-en-op-status-zetten.md) |
| ASS-30 | Een klant lezen en de klantkaart | lokaal aan; op afstand route 404 | [ass-30-een-klant-lezen-en-de-klantkaart.md](functionaliteiten/gesprekstools/ass-30-een-klant-lezen-en-de-klantkaart.md) |
| ASS-31 | Een klantprofiel of contactpersoon bijwerken | lokaal aan; op afstand route 404 | [ass-31-een-klantprofiel-of-contactpersoon-bijwerken.md](functionaliteiten/gesprekstools/ass-31-een-klantprofiel-of-contactpersoon-bijwerken.md) |
| ASS-32 | Ketenstappen lezen | lokaal aan; op afstand route 404 | [ass-32-ketenstappen-lezen.md](functionaliteiten/gesprekstools/ass-32-ketenstappen-lezen.md) |
| ASS-33 | Mail zoeken, lezen en aan een project hangen | aan | [ass-33-mail-zoeken-lezen-en-aan-een-project-hangen.md](functionaliteiten/gesprekstools/ass-33-mail-zoeken-lezen-en-aan-een-project-hangen.md) |
| ASS-34 | De status van een klant, offerte of gesprek via Claude (project_status) | aan | [ass-34-de-status-van-een-klant-offerte-of-gesprek-via-claude.md](functionaliteiten/gesprekstools/ass-34-de-status-van-een-klant-offerte-of-gesprek-via-claude.md) |
| ASS-35 | Orders lezen, een PO koppelen en een offerte op akkoord | aan, alleen lokaal | [ass-35-orders-lezen-een-po-koppelen-en-een-offerte-op-akkoord.md](functionaliteiten/gesprekstools/ass-35-orders-lezen-een-po-koppelen-en-een-offerte-op-akkoord.md) |
| ASS-36 | Een webofferte-bundel publiceren | aan | [ass-36-een-webofferte-bundel-publiceren.md](functionaliteiten/gesprekstools/ass-36-een-webofferte-bundel-publiceren.md) |
| ASS-37 | Tips van de board en de stand van Learning lezen | aan; volgt de schakelaar van tips en Learning | [ass-37-tips-van-de-board-en-learning-lezen.md](functionaliteiten/gesprekstools/ass-37-tips-van-de-board-en-learning-lezen.md) |
| ASS-38 | Een gesprek vastleggen (leg_vast) | aan | [ass-38-een-gesprek-vastleggen.md](functionaliteiten/gesprekstools/ass-38-een-gesprek-vastleggen.md) |
| ASS-39 | De tools die alleen lokaal bestaan (privé, HR en chat) | aan, alleen lokaal | [ass-39-de-tools-die-alleen-lokaal-bestaan.md](functionaliteiten/gesprekstools/ass-39-de-tools-die-alleen-lokaal-bestaan.md) |

### Vraag DZT (`functionaliteiten/vraag-dzt/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| ASS-40 | Wie Vraag DZT ziet: de schakelaar vraagdzt | instelling `vraagdzt` (beginwaarde `eigenaar`) | [ass-40-wie-vraag-dzt-ziet-de-schakelaar.md](functionaliteiten/vraag-dzt/ass-40-wie-vraag-dzt-ziet-de-schakelaar.md) |
| ASS-41 | Een vraag stellen: sleutels, regels en de eigen index | instelling `vraagdzt` | [ass-41-een-vraag-stellen-sleutels-regels-en-de-eigen-index.md](functionaliteiten/vraag-dzt/ass-41-een-vraag-stellen-sleutels-regels-en-de-eigen-index.md) |
| ASS-42 | De vraag aan de assistent op een tik | instelling `vraagdzt` | [ass-42-de-vraag-aan-de-assistent-op-een-tik.md](functionaliteiten/vraag-dzt/ass-42-de-vraag-aan-de-assistent-op-een-tik.md) |
| ASS-43 | Een duim op een antwoord | aan; soort `vraag` achter `vraagdzt` | [ass-43-een-duim-op-een-antwoord.md](functionaliteiten/vraag-dzt/ass-43-een-duim-op-een-antwoord.md) |
| ASS-44 | Regels en meting lezen | aan; geen scherm | [ass-44-regels-en-meting-lezen.md](functionaliteiten/vraag-dzt/ass-44-regels-en-meting-lezen.md) |
| ASS-45 | Een regel aanzetten of terug in de schaduw | aan; zaairegels in de schaduw | [ass-45-een-regel-aanzetten-of-terug-in-de-schaduw.md](functionaliteiten/vraag-dzt/ass-45-een-regel-aanzetten-of-terug-in-de-schaduw.md) |
| ASS-46 | Een beslisboom keuren | aan | [ass-46-een-beslisboom-keuren.md](functionaliteiten/vraag-dzt/ass-46-een-beslisboom-keuren.md) |
| ASS-47 | Een beslisboom openen en aflopen | instelling `vraagdzt` | [ass-47-een-beslisboom-openen-en-aflopen.md](functionaliteiten/vraag-dzt/ass-47-een-beslisboom-openen-en-aflopen.md) |
| ASS-48 | Wat we al weten bij een ticket | instelling `vraagdzt` | [ass-48-wat-we-al-weten-bij-een-ticket.md](functionaliteiten/vraag-dzt/ass-48-wat-we-al-weten-bij-een-ticket.md) |
| ASS-49 | Vraag DZT van oktober zetten en de laatste vragen lijsten (beheerscript `scripts/vraag.mjs`) | commando `npm run vraag`; `vraag_team` op `uit` na migratie 1344 | [ass-49-vraag-dzt-van-oktober-zetten-en-de-vragen-lijsten.md](functionaliteiten/vraag-dzt/ass-49-vraag-dzt-van-oktober-zetten-en-de-vragen-lijsten.md) |
| ASS-50 | Vraag DZT voor het team (versie van oktober) | uit: `vraag_team` op `uit` sinds migratie 1344 | [ass-50-vraag-dzt-voor-het-team-van-oktober.md](functionaliteiten/vraag-dzt/ass-50-vraag-dzt-voor-het-team-van-oktober.md) |

## Routes van deze module

| Route | Functionaliteit |
|---|---|
| `GET /api/assistant/v1/health` | ASS-01 |
| alle routes onder `/api/assistant/v1` (keuring) | ASS-02 |
| `POST /api/assistant/v1/sessions`, `DELETE /api/assistant/v1/sessions/:id` | ASS-03 |
| `POST /api/assistant/v1/sessions/:id/messages` | ASS-04 |
| `POST /api/assistant/v1/proposals/:id/confirm`, `POST /api/assistant/v1/proposals/:id/cancel` | ASS-05 |
| `GET /api/assistant/v1/briefing` | ASS-06 |
| `GET /api/assistant/v1/agenda` | ASS-07 |
| `GET /api/scherm/stroom` | ASS-08 |
| `POST /api/scherm` | ASS-09, ASS-23 |
| `GET /api/project` | ASS-12, ASS-34 |
| `POST /api/gespreknotities` | ASS-13, ASS-38 |
| `GET /api/gespreknotities` | ASS-14 |
| `POST /` en `POST /mcp` op de koppeling op afstand | ASS-16 |
| `POST /api/vraagdzt` | ASS-41 |
| `POST /api/vraagdzt/:id/ai` | ASS-42 |
| `POST /api/vraagdztduim` | ASS-43 |
| `GET /api/vraagdztregels` | ASS-44 |
| `POST /api/vraagdztregel` | ASS-45 |
| `GET /api/vraagdztboom` | ASS-47 |
| `GET /api/werk/:id/weten` | ASS-48 |
| geen route: het commando `npm run vraag` | ASS-49 |
| `GET /api/vraag`, `POST /api/vraag` | ASS-50 |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen (andere modules, extern, Claude) | [koppelingen.md](koppelingen.md) |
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
| `scripts/vraag.mjs` | `uitrol-en-bewaking` | 0 | 1 |

Beschreven op 21 december 2026 in ASS-49.

**Later erbij gekomen (21 december 2026):** besluit Losseny, 21 december 2026 (*"alles klopt"* op het advies van Claude). `kantoor/vraag.mjs` en `kantoor/dzt-voor-het-team.md` kwamen van de module kantoor-motor. Het is de oudere Vraag DZT van oktober; de nieuwe in `vraagdzt/` vervangt hem sinds migratie 1344 (`migraties/1344-vraagdzt.sql:8`, `migraties/1344-vraagdzt.sql:35`) en het beheerscript `scripts/vraag.mjs` (ASS-49) bedient hem. Zo staan de oude en de nieuwe Vraag DZT bij elkaar. Beide bestanden zijn op 21 december 2026 helemaal gelezen en beschreven in [ASS-50](functionaliteiten/vraag-dzt/ass-50-vraag-dzt-voor-het-team-van-oktober.md). De oude beschrijving in kantoor-motor (KTM-46) is weggehaald; daar staat alleen nog een verwijzing (besluit Losseny, 21 december 2026). De tabel onder Afbakening en bestanden, Wie mag wat, de lijst van functionaliteiten, de routes en de onderwerpbestanden zijn hierop aangepast. Het toetsbestand `kantoor/toets-vraag.mjs` blijft bij kantoor-motor.
