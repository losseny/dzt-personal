# Ritten en reiskosten: herkomst

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten alleen zoals ze in de bron staan. Waar een citaat een klantnaam of plaats bevat, staat alleen de strekking.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 13 oktober 2026 | Dennie | besluit | Doel van ritten: "mensen geven per dag of agendapunt aan hoe ze er zijn gekomen en waarmee er betaald is, zodat ik een overzicht heb." Geen GPS; afstand is wat de medewerker invult | `migraties/016-ritten.sql:1-3`; `CLAUDE.md` (Ritten (module 3A, 13 okt 2026)) |
| 13 oktober 2026 | Dennie | besluit | "alle 4": export voor salaris, km doorbelasten, Amex naast de ritten, ritten in het raster | `migraties/017-ritten-export-factuur-amex.sql:1-2` |
| 14 oktober 2026 | Dennie | gezegd | "uiteindelijk wil ik dat kilometers etc allemaal worden uitgerekend vanuit het adres waar ze vanuit reizen"; keuzes: een voorstel dat de medewerker aanpast, het adres ziet alleen de medewerker zelf | `vertrekadres.mjs:2-4`; `migraties/024-vertrekadres.sql:1-2` |
| 14 oktober 2026 | Dennie | besluit | Ritten nalopen: "ja bouw het, alleen eigen auto" | `ritnalopen.mjs:2`; `ritten/schermen.js:31` |
| 14 oktober 2026 | Dennie | besluit | Betaalwijze per vervoer: "25 cent per km is voor eigen auto, auto van de zaak is tankpas, train is voorschieten of NS business pas, huurauto is op AMEX van de zaak" | `migraties/601-rit-betaalwijzen.sql:1-2`; `app.js:1684-1686` |
| 14 oktober 2026 | Dennie | waarneming | Na een training naar huis en niet naar zijn vertrekadres: daarom een ander begin- of eindpunt (`van`, `terug`) | `vertrekadres.mjs:70-73`; `app.js:1770` |
| 14 oktober 2026 | niet genoemd | regel | Eén rit is één lus per afspraak: heen en terug samen in `km_hm`; een tweede rit met km op dezelfde dag telde de terugweg dubbel | `ritten.mjs:7`; `app.js:1849` |
| 14 oktober 2026 | Dennie | besluit | Correctie na goedkeuring: "beoordelaar, met reden" | `CLAUDE.md` (Ritten en bonnen: correctie en doorbelasten (14 okt 2026)) |
| 15 oktober 2026 | Dennie | gevraagd | Parkeerbon bij een rit: "als je auto kiest ... dat je dan parkeerbon moet kiezen om die te kunnen declareren" | `migraties/028-rit-parkeerbon.sql:1-2` |
| 15 oktober 2026 | Dennie | gevraagd | Het ritvenster "mooier en netter, kleiner" | `app.js:1724-1727` |
| 15 oktober 2026 | niet genoemd | regel | Eigen auto: de km-vergoeding rekent het portaal; het bedrag van het oude formulier vervalt; parkeren of tol is een bon | `ritten.mjs:31-32` |
| [onbekend] | Dennie | gezegd | Het tarief voor eigen auto mag de medewerker zien ("25 cent per km") | `ritten.mjs:209` |
| 27 oktober 2026 | Dennie | gezegd | "medewerker gaat naar kantoor of naar klanten, dus hij moet ritten kunnen invoeren makkelijk"; `rit.eigen` voor de stagiair | `migraties/996-urenapp.sql:3-5` |
| 27 oktober 2026 | niet genoemd | regel | Km vanaf kantoor in de Uren-app (het bedrijfsadres uit Beheer) | `vertrekadres.mjs:77` |
| 11 november 2026 | Dennie | waarneming | Hij vloog voor een klant en kon dat niet kwijt: vervoer Vliegtuig, zonder km | `migraties/1154-rit-vliegtuig.sql:1-2` |
| 16 november 2026 | niet genoemd | waarneming | Eerdere bestemmingen alleen uit ritten heen en terug: na een hotelweek in oktober stond er een verkeerd voorstel | `ritten.mjs:194-195` |
| 16 november 2026 | niet genoemd | regel | Een plek met een eigen adres: de naam wordt het adres voor de routevraag | `vertrekadres.mjs:84`; `migraties/1185-reisrij.sql:15` |
| 17 november 2026 | Dennie | gezegd | "Voor beurzen heb ik nog geen optie": `rit.doel` beurs | `migraties/1187-rit-doel.sql:1-5` |
| 17 november 2026 | niet genoemd | regel | Bonnen gaan vanaf deze datum alleen via de declaratiebundel en nooit ook in de ritexport | `ritten.mjs:160-161` |
| 20 november 2026 | Dennie | gevraagd | "als je weet dat ik naar het buitenland ben geweest, dat je in een vrij moment in mijn agenda plant om die reiskosten in te voeren in het portaal en ook een to-do aan te maken ... Booking.com, KLM, dat soort dingen kun je al klaarzetten." | `reiskosten.mjs:2-4`; `CLAUDE.md` (Reiskosten bij een buitenlandreis (20 november 2026)) |
| 20 november 2026 | Dennie | besluit | Dagvergoeding "€85 per dag per persoon"; dezelfde middag "doe maar €100" | `migraties/1270-reiskosten-buitenland.sql:52`; `migraties/1275-reisbudget-verslag-web.sql:2` |
| 20 november 2026 | Dennie | besluit | Reisbudget per project: "Ja, goed idee. Dus dan weten we ook wanneer we even een extra budget moeten aanvragen." | `migraties/1275-reisbudget-verslag-web.sql:3-4` |
| 20 november 2026 | Dennie | gezegd | Twee hotels op dezelfde nachten in verschillende plaatsen hoorden bij verschillende projecten: een reis per plek en het project per plaats (strekking; het citaat noemt plaatsen en een klant) | `migraties/1276-reis-plek-project.sql:1-6`; `reiskosten.mjs:102-104` |
| 24 november 2026 | Dennie | besluit | Wat van het reisbudget afgaat: "wij doen gewoon per dag, 100 euro en dan reiskosten zijn travel hours, auto, hotel, vlucht"; werkuren niet | `reiskosten.mjs:184-185` |
| 24 november 2026 | Dennie | besluit | Een reisuurtarief per project (strekking; het citaat noemt een klant) | `migraties/1292-reisuur-tarief.sql:1-2` |
| 24 november 2026 | niet genoemd | regel | Een rit op een project met een reisbudget gaat van het budget af en nooit apart op de factuur | `ritten.mjs:64` |
| 24 november 2026 | niet genoemd | regel | AMEX staat op de naam van de eigenaar: alleen hij ziet de regels en leest in | `ritten.mjs:168`; `CLAUDE.md` (AMEX per maand) |
| 25 november 2026 | Dennie | besluit | "Alleen PM kan het zien in de projecten" | `reiskosten.mjs:268`; `CLAUDE.md` (Reiskosten per project alleen voor de projectleider) |
| 25 november 2026 | Dennie | besluit | "alles wat betreft geld is alleen voor mijn ogen"; op de vraag wie nog: "Alleen ik": tarieven alleen voor de eigenaar | `server.mjs:319-322` |
| 25 november 2026 | Dennie | besluit | "Hele overzicht": Ritten en bonnen en Ritten nalopen uit Command naar een gedeeld bestand, ook in de Uren-app | `ritten/schermen.js:2-3`; `urenapp/urenapp.js:1621` |
| 30 november 2026 | Dennie | gevraagd | De tab Reiskosten: "dat je daarop klikt op reiskosten en dat dan een apart dashboard wordt met alles erop en eraan"; "bouw de reisstap maar" | `werk/scherm.js:3825-3826`; `migraties/1325-reiskosten-tab.sql:1-3` |
| 30 november 2026 | niet genoemd | regel | Het Amex-afschrift als PDF inlezen | `ritten.mjs:387-388` |
| 1 december 2026 | Dennie | besluit | Command uit beeld: "ik wil dat alle voorstellen ook uit command gaan ... zo simpel mogelijk" en "je kan alles toch doen"; schermen gaan naar het portaal | `app.js:112-113` |
| 19 december 2026 | Dennie | besluit | Keuze 15, "volgens advies": de eigenaar in reiskosten is zijn adres, niet alleen `cc.eigenaar` | `reiskosten.mjs:277-278` |
