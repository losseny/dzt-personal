# Notities: herkomst

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | Dennie | gevraagd | "een notes-sectie om notities voor projecten te maken"; per project of algemeen, gedeeld of privé, offline-klaar | `migraties/020-notities.sql:1-4` |
| 13 oktober 2026 | Dennie | besluit | "notities mogen syncen naar Notion", één richting; privé gaat nooit mee | `migraties/020-notities.sql:18` |
| 14 oktober 2026 | Dennie | gezegd | De sleutel voor de Notion-kopie mag die van het Command Center zijn: "kan je uit de command center halen" | `notion-notities.mjs:19` |
| 15 oktober 2026 | Dennie | gevraagd | "automatisch sorteren op projecten ... gewoon in de notitie tekst" | `notities.mjs:59`, `notities.mjs:270` |
| 27 oktober 2026 | Dennie | besluit | Dynamische notities: naar Notion op de klant- of projectpagina, de AI-check vanzelf na opslaan, bij Voorbereiden open vragen en achtergrond, todo's met deadline vanzelf | `migraties/1004-notitie-dynamisch.sql:1-5`, `notitie-ai.mjs:1-4`, `notion-notities.mjs:6` |
| 27 oktober 2026 | Dennie | gezegd | Voorbereiden: "welke antwoorden moet ik krijgen ... dat ik die daar dan ook kan invullen" | `notities.mjs:127`, `app.js:2494-2496` |
| 28 oktober 2026 | Dennie | gezegd | Vragen uit de meetingvoorbereiding blijven staan: "er zijn echt wel diepere vragen en missende puzzelstukjes" | `migraties/1005-notitie-voorbereiding.sql:1-2` |
| 28 oktober 2026 | Dennie | gevraagd | Notitie verwerken: ordenen, naar Notion, todo's en "email drafts klaarzetten" | `migraties/1006-notitie-verwerken.sql:1-3` |
| 28 oktober 2026 | Dennie | besluit | Klantdossier uit notities: "één groot dashboard ... van de open vragen"; gekozen: vanzelf en meteen aan, niet meer ordenen, Notion elk uur; "Vanzelf, meteen aan" | `migraties/1007-klantdossier.sql:1-5`, `migraties/1007-klantdossier.sql:40`, `notitie-dossier.mjs:1-5` |
| 28 oktober 2026 | Dennie | gevraagd | "invoervelden ... open vragen, to-do's, opmerkingen, mails ... zonder dat AI ertussen zit" | `notities.mjs:198-199`, `migraties/1007-klantdossier.sql:4-5` |
| 28 oktober 2026 | Dennie | gezegd | De notitie als notitie-app: "aan de linkerkant het project, aan de rechterkant de notitie" | `app.js:2026-2029` |
| 28 oktober 2026 | Dennie | besluit | Concepten niet meer automatisch: "ik wil vanaf nu concepten kunnen klaarzetten vanuit mijn app en niet automatisch" | `notitie-dossier.mjs:189`, `migraties/1044-concept-voorstel.sql:1-3` |
| 29 oktober 2026 | [onbekend] | regel | Chief (het agent-account) ziet geen privé-notities; privé gaat nooit naar een model | `CLAUDE.md` (Notities, regels 551-552); `notities.mjs:43` |
| 30 oktober 2026 | Dennie | besluit | Een eigen schakelaar voor mailvoorstellen uit notities: "Alleen notities"; begint uit | `migraties/1051-notitie-mailvoorstel.sql:1-2`, `notitie-dossier.mjs:190-191` |
| 30 oktober 2026 | Dennie | besluit | Todo's uit een notitie met wie het oppakt en de soort; daarna "ook zonder mijn Ja als echte todo in Kleine to-do's" | `migraties/1053-dossier-oppakker.sql:1-3`, `notitie-dossier.mjs:14` |
| 30 oktober 2026 | Dennie | gevraagd | "bij een notities wil ik een terug button waar ik ook kan zien dat die opslaat" | `app.js:2236` |
| 8 november 2026 | Dennie | besluit | Foto van een notitieblok: "doe allebei maar dan gaan we testen wat beste werkt" | `notities.mjs:15`, `app.js:2247` |
| 10 november 2026 | Dennie | besluit | Eén meeting per project per dag in één notitie | `migraties/1150-meeting-per-dag.sql:1-2` |
| 12 november 2026 | [onbekend] | regel | De projectherkenning bij een notitie alleen als het zeker is | `notities.mjs:63` |
| 18 november 2026 | Dennie | besluit | Kleine to-do's naar PostgreSQL: "Het moet allemaal via de portal en dan met de MCP" | `mail/todo-db.mjs:1-3` |
| 18 november 2026 | [onbekend] | waarneming | De notitiekopie naar Notion en de dossierpagina zijn weg; plan `plannen/notion-eruit-18nov.md` (buiten de repo) | `server.mjs:2344-2345`, `server.mjs:2351` |
| 21 november 2026 | Dennie | besluit | Een stap bij een klant met een project wordt een projecttaak: "Projecttaak als er een project is" | `notitie-dossier.mjs:275-278` |
| 25 november 2026 | [onbekend] | regel | Notities, ook het Command-scherm, alleen voor de eigenaar op het portaal | `dzt-schil.js:681` |
| 1 december 2026 | Dennie | besluit | Notities als volgend scherm van Command naar het portaal; zonder kopie in de browser | `portaal/portaal.js:2211-2214` |
| 1 december 2026 | Dennie | gezegd | Command uit beeld: "ik wil dat alle voorstellen ook uit command gaan ... zo simpel mogelijk" | `app.js:112-113` |
| 19 december 2026 | Dennie | gevraagd | "wil je command migreren naar portal" | `app.js:115` |
