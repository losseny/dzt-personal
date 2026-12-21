# Kansen: herkomst

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 2 oktober 2026 | Dennie | besluit | Opvolgen in Sales overnemen uit het oude Command Center (uitzondering 9) | commentaar `opvolgen/kern.mjs:2` |
| 12 oktober 2026 | Dennie | besluit | Notion is de schrijver van sales; de eigen deal-tabel staat achter `sales.eigen_pipeline` (uit) | `migraties/006-koppelingen-en-flags.sql:9`; `CLAUDE.md:43-45` |
| 12 oktober 2026 | [onbekend] | regel | Een deal is een kans bij een klant; de waarde is een raming exclusief btw, geen offertebedrag | `migraties/001-basis.sql:88-90` |
| 13 oktober 2026 | [onbekend] | besluit | Besluit A: Opvolgen rechtstreeks, alleen de eigenaar, schakelaar `cc.opvolgen` | commentaar `opvolgen/routes.mjs:2`; `CLAUDE.md:742` |
| 14 oktober 2026 | [onbekend] | regel | Opvolgen in Sales gebouwd (migratie 504) | `CLAUDE.md:738` |
| 20 oktober 2026 | [onbekend] | regel | AI-samenvatting zonder adressen, hooguit 400 tekens; klantrelatie en prioriteit voor de klantkaart | commentaar `opvolgen/kern.mjs:19`, `opvolgen/kern.mjs:42` |
| 21 oktober 2026 | [onbekend] | waarneming | Datacheck: het laatste mailcontact telt mee voor "dagen stil" | commentaar `opvolgen/kern.mjs:61-62`, `opvolgen/routes.mjs:50` |
| 29 oktober 2026 | Dennie | gezegd | *"ik wil ook flink werken aan het sales gedeelte van onze dashboard en denk dat we die ook even apart moeten bouwen voor nu in sales.dztechnologies.dev"* | `migraties/1030-salesapp.sql:3-4`; `CLAUDE.md:1721-1722` |
| 29 oktober 2026 | [onbekend] | besluit | Besluit 2: rol sales in het rechtenmodel (recht `sales.gebruiken`), nog voor geen rol | `migraties/1030-salesapp.sql:9-10`; commentaar `salesapp/routes.mjs:13` |
| 29 oktober 2026 | Claude | besluit | Winkans en doorlooptijd over 12 maanden ("keuze van Claude") | commentaar `salesapp/kern.mjs:14` |
| 30 oktober 2026 | Dennie | gezegd | Bij een dealbord: *"kwa design en workability is het niks, we moeten minimaal dit hebben"* | commentaar `salesapp/bord.mjs:2-3`, `salesapp/salesapp.js:2-3` |
| 30 oktober 2026 | Dennie | besluit | *"altijd"* op de vraag of de app op zijn klik waarde, kans en sluiting mag schrijven | commentaar `salesapp/routes.mjs:7-8` |
| 30 oktober 2026 | Dennie | besluit | *"na 45 dagen stil, tijd voor opvolg concept"* | commentaar `salesapp/kern.mjs:101` |
| 30 oktober 2026 | Dennie | besluit | De vaste opvolgtekst in zijn woorden; daarnaast een AI-voorstel als aparte knop | commentaar `opvolgen/kern.mjs:117-118`, `salesapp/aivoorstel.mjs:2` |
| 30 oktober 2026 | Dennie | gezegd | *"het is een lange lijst, geen idee wat ik moet doen"* (Klaar en Vandaag in groepen) | commentaar `salesapp/salesapp.js:290` |
| 30 oktober 2026 | Dennie | gevraagd | Terug kunnen naar Command vanuit een losse schil | commentaar `salesapp/salesapp.js:36` |
| 2 november 2026 | [onbekend] | regel | Eerste versie van de import (stap 0-1) | commentaar `salesdb/import.mjs:2` |
| 3 november 2026 | Dennie | besluit | Acquisitie: *"Breid wat we al hebben uit"*, *"Ik wil echt een trechter, journey van lead tot klant"*; capaciteit 10 per week, alleen hijzelf prospecteert | `migraties/1065-acquisitie.sql:1-3`, `migraties/1065-acquisitie.sql:55`; `CLAUDE.md:2625-2626` |
| 3 november 2026 | Claude | besluit | Periode van 90 dagen en houdbaarheid van een signaal ("keuze van Claude") | commentaar `acquisitie/kern.mjs:6-7` |
| 4 november 2026 | Dennie | besluit | Overzicht met tellers als filter: *"bouw alles"* | commentaar `salesapp/salesapp.js:101` |
| [onbekend] | Claude | besluit | De zones Net stil, Afgekoeld en Bijna vergeten in Opvolgen ("keuze van Claude, voor te leggen aan Dennie") | commentaar `app.js:8558-8560` |
| 12 november 2026 | [onbekend] | regel | Sales op het portaal alleen voor de eigenaar | commentaar `server.mjs:262-264`; `CLAUDE.md:1731` |
| 15 november 2026 | Dennie | besluit | *"saleswerk volledig in DZT ... PostgreSQL is primaire opslag; reguliere saleshandelingen werken zonder Notion. Eén saleskans = één blijvend intern ID"* | `migraties/1166-saleskansen.sql:1-2`; commentaar `salesdb/kansen.mjs:2-4`; `CLAUDE.md:1807-1808` |
| 15 november 2026 | Dennie | gezegd | Een twijfelgeval op Lost: *"gewoon op de verloren maar ooit in contact mee geweest"* | commentaar `salesapp/salesapp.js:130-131` |
| 16 november 2026 | Dennie | besluit | Bijwerken van een voorbije of lege sluiting: *"Punt 1 en 2"* | commentaar `salesapp/salesapp.js:133` |
| 19 november 2026 | Dennie | gevraagd | Het formulier van neryx.io koppelen aan Sales | `migraties/1225-webaanvraag.sql:1-2`; commentaar `webaanvraag/aanvraag.mjs:2-3` |
| 19 november 2026 | Dennie | besluit | Eén Sales Vandaag in DZT Sales: *"Ja, volgens advies"* | commentaar `salesapp/salesapp.js:337`, `dzt-schil.js:671` |
| 21 november 2026 | Dennie | besluit | Een offerte hangt aan zijn kans: *"Bij de kans, alleen jij"*; de uitwerking koos Claude | `migraties/1280-offerte-kans-koppelen.sql:1-2` |
| 1 december 2026 | [onbekend] | regel | Op het portaal blijven de links van Sales in het portaal | commentaar `salesapp/salesapp.js:9` |
| 14 december 2026 | Dennie | besluit | Een ticket dat sales is, wordt een kans (`ticket_naar_sales`) | commentaar `urenmcp/mcp.mjs:584-585` |
| 15 december 2026 | Dennie | besluit | Compleetheid van een kans: *"ok doe maar, maar subtiel"* | commentaar `salesapp/salesapp.js:525` |
| 20 december 2026 | Dennie | besluit | De rem op het formulier van neryx.io: *"alles volgens advies"* | `migraties/1613-webaanvraag-afgekeurd.sql:1` |
| 20 december 2026 | Dennie | besluit | Kansen lezen op het portaal met `deal.lezen`: *"1 maar alles van command moet naar de portal"* | commentaar `server.mjs:309` |
