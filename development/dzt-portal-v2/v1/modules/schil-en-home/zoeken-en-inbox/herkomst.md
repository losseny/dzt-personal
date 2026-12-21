# Zoeken en inbox: herkomst

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat hier staat, komt uit commentaar in de code, de koppen van migraties en `CLAUDE.md`. Een citaat staat er alleen als het zo in de bron staat. Citaten met de naam van een klant of een collega zijn niet overgenomen; dan staat alleen de strekking met de vindplaats.

## Zoeken

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 2 november 2026 | Dennie | besluit | Iedereen zoekt, maar alleen binnen de eigen rechten; een eigen full-text index in PostgreSQL, deterministisch, geen AI | `zoek/zoek.mjs:2-3`, `migraties/1058-zoeken.sql:1-2` |
| 2 november 2026 | `[onbekend]` | regel | Geen aparte indextabel: één route doorzoekt de tabellen zelf, zodat er niets te synchroniseren is | `zoek/zoek.mjs:5-7`, `migraties/1058-zoeken.sql:2-4` |
| 19 en 22 oktober 2026 | Dennie | gezegd | Op de telefoon komt het toetsenbord pas als hij zelf in het veld tikt: "alleen als ik erin tik" | `zoek/scherm.js:4` |
| 3 november 2026 | Dennie | besluit | Accenten tellen niet bij zoeken | `migraties/1060-zoeken-accenten.sql:1`, `zoek/zoek.mjs:45` |
| 13 november 2026 | Dennie | gezegd | "zoekfunctie is ook weg en werkt niet goed als je op klantnaam zoekt"; daarna buiten Command alleen de teambronnen | `zoek/toets.mjs:131`, `zoek/zoek.mjs:20-22` |
| 13 november 2026 | Dennie | gezegd | De titel van een project krijgt de klant ervoor (citaat met een klantnaam niet overgenomen) | `zoek/zoek.mjs:84` |
| 13 november 2026 | `[onbekend]` | waarneming | Een taak of ticket was niet te vinden op de naam van zijn project of klant; daarna drie takken per bron (voorbeeld met een naam niet overgenomen) | `zoek/zoek.mjs:89-91` |
| 13 november 2026 | `[onbekend]` | regel | Partner en marketing zoeken nooit, ook zonder het slot van de server | `zoek/zoek.mjs:215` |
| 13 november 2026 | `[onbekend]` | regel | Bij een treffer gaan de klant en wie het oppakt mee voor het logo en de foto | `zoek/zoek.mjs:195` |
| 4 december 2026 | `[onbekend]` | regel | Mail wordt op de hele tekst van een bericht doorzocht (mailclient fase 3) | `zoek/zoek.mjs:58`, `migraties/1356-mail-zoeken-hele-tekst.sql:3-4` |
| 13 december 2026 | `[onbekend]` | regel | Vertrouwelijke rapporten vinden alleen de eigenaar en de projectleider | `zoek/zoek.mjs:26`, `zoek/toets.mjs:93` |

## Inbox

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 3 november 2026 | Dennie | besluit | De inbox: "Volgens advies", op een plan dat buiten de repo staat | `migraties/1080-inbox.sql:1`, `inbox/routes.mjs:2` |
| 3 november 2026 | `[onbekend]` | regel | De database meldt zelf met triggers, zodat elke schrijver meedoet; in een regel nooit de tekst van een opmerking | `migraties/1080-inbox.sql:2-4`, `inbox/routes.mjs:14` |
| 4 november 2026 | Dennie | gezegd | "ja dat belletje en die postvak in wil ik dus module breed" | `migraties/1105-inbox-breed.sql:1` |
| 13 november 2026 | `[onbekend]` | waarneming | De eigenaar kreeg nooit bericht van nieuwe feedback; daarna de soort `feedback` | `migraties/1161-feedback-inbox.sql:1-4` |
| 17 november 2026 | Dennie | gevraagd | "maak het inboxpaneel (meldingen) van de DZT Portal goed bruikbaar op de iPhone" | `CLAUDE.md:3100`, sectie "Het inboxpaneel op de telefoon (17 nov 2026)" |
| 17 november 2026 | Dennie | gezegd | "Swipe naar rechts is verwijderen" | `migraties/1195-inbox-weg.sql:1`, `inbox/inbox.js:138` |
| 17 november 2026 | Dennie | gezegd | Wat is er nieuw: "zodat als mensen morgenochtend inloggen, ze zien dat er weer aanpassingen zijn ... en ook zien dat er wat met hun feedback gebeurt" | `inbox/inbox.js:361-362` |
| 17 november 2026 | Dennie | besluit | Een opmerking bij het goedkeuren van een week: "Volgens advies."; het belletje zegt alleen dat er een opmerking is | `migraties/1201-uren-opmerking.sql:1-4` |
| 19 november 2026 | Dennie | gezegd | De mens vooraan in de titel van een melding (citaat met namen niet overgenomen) | `inbox/inbox.js:6-8` |
| 19 november 2026 | Dennie | gezegd | Een uniek begin van de voornaam telt ook bij @naam (citaat met een naam niet overgenomen) | `migraties/1224-noemen-begin.sql:1-4` |
| 19 november 2026 | Dennie | besluit | De punten van een collega over Mijn DZT worden verwerkt; `inbox_meld` meldt daarna nooit aan een klantaccount | `migraties/1222-mijn-gesprek.sql:1-10` |
| 20 november 2026 | Dennie | gezegd | "die mag wat uitgebreider, meer info en misschien zelfs opties in de regel" | `inbox/routes.mjs:13`, `inbox/inbox.js:178` |
| 20 november 2026 | Dennie | gezegd | "als ik hierop klik dan kom ik niet op de plek waar ik blijkbaar een comment terug moet geven"; daarna opent een melding de taak zelf | `migraties/1254-inbox-taak-open.sql:1-2` |
| 4 december 2026 | Dennie | gezegd | "in notifications moet je alles notifications kunnen verwijderen" | `inbox/routes.mjs:38` |
| 4 december 2026 | Dennie | gezegd | "misschien dus mail, notification en chat in 1 overzicht?", op het advies "Ja, allebei" | `inbox/inbox.js:84` |
| 4 december 2026 | Dennie | gezegd | "de naam mag naar inbox gaan (en dan duidelijk zien of het een chat is, notification of email)" | `inbox/inbox.js:89` |
| 4 december 2026 | Dennie | gezegd | "deze @ werkt niet" en "miss meteen op naam kunnen zetten met deadline" | `inbox/inbox.js:189-191` |
| 4 december 2026 | Dennie | gezegd | "nieuwe notificaties van dzt portal in de werkbalk, nieuwe berichten aantal"; op het advies "Ja, bouw dat" | `inbox/inbox.js:410-411` |
| 14 december 2026 | Dennie | gezegd | "een aparte chat icoon" en "1 plek waar ook je @ uitkomen" | `inbox/inbox.js:56` |
| 14 december 2026 | Dennie | gezegd | "chat en notificaties apart van elkaar (en samenkomend in berichten centrum) denk aan fm27" | `inbox/inbox.js:61`, `CLAUDE.md:3652`, sectie "Het berichtencentrum en de triagemelding (14 december 2026, migratie 1455)" |
| 14 december 2026 | Dennie | gezegd | "alles gelezen is wel belletje" | `inbox/routes.mjs:40` |
| 14 december 2026 | `[onbekend]` | regel | Chat en vermeldingen hebben hun eigen 50 in de lijst | `inbox/routes.mjs:15` |
| 15 december 2026 | Dennie | gezegd | Kiezen vanuit het belletje: "ok doe maar, maar subtiel" | `inbox/inbox.js:229` |
| 20 december 2026 | `[onbekend]` | regel | Autovacuum strakker voor onder meer `inbox` (verbeterpunt 36) | `migraties/1650-autovacuum-drukke-tabellen.sql:1-13` |

## Eigen todo's

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 5 november 2026 | Dennie | besluit | Een echte privélijst per persoon: "2 idd en dat je hem aan een project kan hangen wanneer je dat wilt" | `eigentodo/routes.mjs:2`, `migraties/1130-eigen-todo.sql:1-2` |
| 5 november 2026 | `[onbekend]` | gezegd | Aanpassen in de regel zelf: "al deze verbeteringen moeten ook in ... todo" | `portaal/portaal.js:993` |
| 5 november 2026 | `[onbekend]` | waarneming | Dubbel opslaan bij dubbelklik of dubbel Enter (QA); daarna gaat de knop uit tijdens het opslaan | `portaal/portaal.js:1008` |
| 5 november 2026 | `[onbekend]` | waarneming | Een id groter dan een integer gaf een serverfout (QA); daarna de bovengrens in `isId` | `hulp.mjs:9` |
