# Klanten: herkomst

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten staan zo in de bron. Een klantnaam in een citaat of commentaar is weggelaten.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 15 oktober 2026 | Dennie | gevraagd | *"klant profielen ... met info uit notion maar ook de locatie, contact personen, wat doen ze, wat hebben we geleverd, waar staat de documentatie, wat is het laatste contact en met wie"* | `klanten/kern.mjs:2-3`; `CLAUDE.md`, Klantprofielen (15 okt 2026), regels 1010-1013 |
| 15 oktober 2026 | Dennie | besluit | Iedereen met een account ziet het profiel; offertes, deals en bedragen alleen met de rechten; vrije notities alleen voor een admin; uren per locatie met `rapport.alle`; het overzicht toont de klanten van DZT Uren | `klanten/routes.mjs:5-11`; `CLAUDE.md` regels 1014-1019 |
| 15 oktober 2026 | Dennie | besluit | "Loopt via" (integrator) is een veld in DZT Uren, één niveau, nooit via zichzelf | `migraties/027-klant-via.sql:1-3`; `server.mjs:854` |
| 19 oktober 2026 | Dennie | gevraagd | *"Kan je bij klanten geen logo's zetten"*; nooit via een logodienst van derden | `klanten/logo.mjs:2-3` |
| 19 oktober 2026 | Dennie | gevraagd | *"offertes / todo koppelen"*: open todo's per klant via het Gmail-gesprek | `klanten/routes.mjs:140` |
| 20 oktober 2026 | `[onbekend]` | regel | De offerte-import koppelt automatisch, alleen op een domein dat in Domeinen van de klant staat (review 20 oktober) | `klanten/routes.mjs:170-197` |
| 20 oktober 2026 | `[onbekend]` | regel | Je dag: per afspraak de klant via de deelnemers | `klanten/kern.mjs:144-147` |
| 21 oktober 2026 | `[onbekend]` | waarneming | Datacheck: een klant stond "30 dagen stil" terwijl er mail was; daarna `laatsteMail`, zonder automaten (review 21 oktober) | `klanten/routes.mjs:201-206` |
| 29 oktober 2026 | Dennie | gevraagd | *"meer overzicht qua projecten ... zeker als het een integrator is met meerdere klanten eronder"* | `klanten/routes.mjs:281-282` |
| 29 oktober 2026 | Dennie | gevraagd | *"Kan ik dit allemaal nu in het project kaart dashboard zien?"* (inkoop): het blok Inkoop op het profiel (KLA-07). Het bestand `klanten/inkoop.mjs` hoort sinds 21 december 2026 bij orders-en-po; deze regel staat ook in de [herkomst van orders-en-po](../../sales/orders-en-po/herkomst.md) | `klanten/inkoop.mjs:2`; `CLAUDE.md` regels 1028-1034 |
| 29 oktober 2026 | Dennie | besluit | Rapporten op de klantkaart, route B: de PDF in Command; lezen iedereen, erin en eruit alleen de eigenaar | `klanten/documenten.mjs:1-10`; `migraties/1021-klant-document.sql:1-5`; `CLAUDE.md`, Klantrapporten (29 oktober 2026) |
| 4 november 2026 | Dennie | gevraagd | *"t zou wel goed zijn als we die klantkaarten kunnen zien met de documentatie etc erin"*; eerder voor het portaal *"behalve sales, facturen, offertes"* | `klanten/team.mjs:2-3` |
| 4 november 2026 | Dennie | besluit | Verhuisd op 21 december 2026 naar de [herkomst van orders-en-po](../../sales/orders-en-po/herkomst.md): de inkoop uit `werkitem` na de overstap (`klanten/inkoop.mjs`) | zie orders-en-po |
| 18 november 2026 | Dennie | besluit | *"Notion eigenlijk zo snel mogelijk stoppen ... Het moet allemaal via de portal en dan met de MCP."*; klanten in PostgreSQL | `klanten/crm-db.mjs:2-3`; `migraties/1216-crm.sql:1-2`; `CLAUDE.md`, Klanten, contacten, projecten en contracten in PostgreSQL (18 november 2026) |
| 20 november 2026 | Dennie | gevraagd | *"het moet echt voelen als klantreis ... wij moeten precies zien waar de klant staat in de reis"* | `klanten/reis.mjs:1-2` |
| 20 november 2026 | Dennie | gevraagd | Meeting notes als HTML die in de tool aan te passen zijn | `klanten/team.mjs:259-260`; `CLAUDE.md`, Een rapport als webpagina bewerken (20 november 2026) |
| 22 november 2026 | `[onbekend]` | regel | Klanten samenvoegen, alleen de eigenaar; plan `plannen/een-kaart-door-alle-fases-22nov.md` (buiten de repo) | `klanten/routes.mjs:380-381` |
| 22 november 2026 | Dennie | besluit | Geen project vóór het akkoord is geen gat in de klantreis | `klanten/reis.mjs:44` |
| 22 november 2026 | `[onbekend]` | regel | Een integrator per project (migratie 1282) | `klanten/routes.mjs:284`; `migraties/1282-integrator-per-project.sql:3` |
| 23 november 2026 | Dennie | besluit | *"ja ook je laatste verbetering"*: één klantrecord (`klant.profiel` en `klant_contact`) | `migraties/1283-klantprofiel-en-contacten.sql:1-5` |
| 25 november 2026 | Dennie | gevraagd | Het klantprofiel in het portaal: *"Wat doen ze, wie is het contact, hebben ze care, ..."*; tegels in plaats van een lange lijst | `werk/scherm.js:745-746`, `werk/scherm.js:875-876` |
| 25 november 2026 | Dennie | gevraagd | Projectdocumentatie op de klantkaart: *"waarom niet op de klantkaart?"* | `klanten/team.mjs:140` |
| 25 november 2026 | `[onbekend]` | besluit | Schermreview B1: op het portaal één klantenlijst, die van `/werk#klanten` | `app.js:8853` |
| 8 december 2026 | Dennie | besluit | Nieuwe klant?: *"eigenlijk moet het portaal gewoon zodra iemand met een project bezig gaat, automatisch die klant gewoon aanmaken"*, *"Of bij mij bij de feedbackronde het voorbij laten komen"*, op het voorstel *"ja bouwen"* | `klanten/nieuw.mjs:1-3`; `migraties/1395-nieuwe-klant-signaal.sql:1-2` |
| 8 december 2026 | Dennie | besluit | *"Ja, aanzetten"*: Nieuwe klant? aan zonder schaduwweek | `CLAUDE.md` regel 3604 `[alleen documentatie]` |
| 11 december 2026 | `[onbekend]` | regel | Care via de integrator en geen servicecontract op de kaarten | `klanten/routes.mjs:30`, `klanten/team.mjs:185` |
| 12 en 13 december 2026 | Losseny, Dennie | gevraagd, besluit | Losseny: *"liever per project of rol, met een indeling openbaar, intern of vertrouwelijk"*; Dennie: *"bouw"* | `klanten/documenten.mjs:40`; `migraties/1430-klantstand-en-zicht.sql:1-2` |
| 14 december 2026 | Dennie | besluit | *"ja, laat tier uit de Care-contracten afleiden"* | `klanten/kern.mjs:36` |
| 14 december 2026 | Dennie | besluit | *"Zeker, technisch contact op de klantkaart"* | `klanten/crm-schrijf.mjs:30` |
| 14 december 2026 | Dennie | gevraagd | De klant als databasekaart: *"Doe gewoon een database stijl ... minder het verhaal, meer de feiten"* | `klanten/feiten.mjs:2-4`, `klanten/team.mjs:204` |
| 14 december 2026 | Dennie | besluit | *"ja, ID mag blijven"*: toegang op afstand met ID in `klant_feiten` | `CLAUDE.md` regel 1717 |
| 15 december 2026 | Dennie | besluit | De vorm van de laatste vijf tickets: *"ok doe maar, maar subtiel"* | `klanten/team.mjs:152` |
| 19 december 2026 | `[onbekend]` | regel | `POST /api/klanten` met adres en een eerste contactpersoon, voor `klant_aanmaken` | `server.mjs:830` |
| 19 december 2026 | Dennie | besluit | *"wil je command migreren naar portal"*: `app.` stuurt door naar het portaal | `app.js:116`, `app.js:123` |

In de commentaren staan verwijzingen naar plannen buiten de repo (`plannen/klantrapporten-29okt.md`, `plannen/notion-eruit-18nov.md`, `plannen/klantreis-een-waarheid-20nov.md`, `plannen/overstap-rest-4nov.md`, `plannen/review-portaal-snelheid-dubbel-23nov.md`); die zijn niet gelezen.
