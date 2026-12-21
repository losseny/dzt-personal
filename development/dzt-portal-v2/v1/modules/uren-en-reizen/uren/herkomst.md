# Uren: herkomst

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Datum | Wie | Soort (besluit, gezegd, gevraagd) | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | Dennie | besluit | Admin en manager keuren goed en nooit de eigen week; normuren uit Harvest; de agendaweergave komt nu; kosttarieven alleen voor admin en finance | `docs/module-1-uren-opdracht.md` (Besluiten voor de start); `uren.mjs:4-5`; `migraties/009-uren-week.sql:2-3` |
| 13 oktober 2026 | Dennie | gezegd | "mag de agenda wel overnemen als tijd" | `uren.mjs:524` |
| 14 oktober 2026 | Dennie | gevraagd | "check even of je een uren import functie kan maken voor csv / excel format"; keuzes: eigen uren, een admin voor iedereen, vrij formaat met kolommen op naam | `urenimport.mjs:2-3` |
| 16 oktober 2026 | Dennie | gezegd | "mijn week hoeft een ander niet goed te keuren hoor trouwens kwa uren" | `uren.mjs:768-769`; `CLAUDE.md` (Uren: weekroute) |
| 16 oktober 2026 | Dennie | besluit | Een werkblok of potlood van DZT Mail is "nooit als uren"; "Ja, beide" | `uren.mjs:147` |
| 22 oktober 2026 | Dennie | gezegd | "Minder input van de mens, meer automated." | `migraties/029-uren-assistent.sql:2`; `uren.mjs:558`; `CLAUDE.md` (Uren slimmer) |
| 27 oktober 2026 | Dennie | besluit | "Stagiair mét uren"; "Uren van stagiairs keurt de stagebegeleider goed, maar moet makkelijk aangepast kunnen worden naar mij" | `migraties/991-stagiair-uren.sql:2-3`; `server.mjs:325` |
| 27 oktober 2026 | Dennie | gezegd | "medewerker gaat naar kantoor of naar klanten, dus hij moet ritten kunnen invoeren makkelijk" en "iedereen moet gewoon uren invullen" | `migraties/996-urenapp.sql:3` |
| 27 oktober 2026 | Dennie | besluit | De herinnering om 17:00: "Ook ja" | `urenapp/herinnering.mjs:2`; `migraties/998-uren-herinnering.sql:1` |
| 27 oktober 2026 | Dennie | gezegd | "maak duidelijk hoe het werkt door een instructie bij de eerste keer inloggen" | `urenapp/urenapp.js:664` |
| 4 november 2026 | Dennie | gezegd | "beter de regels horizontaal hebben als een dag tijdlijn met suggesties" | `urenapp/logica.js:83`; `urenapp/urenapp.js:413-414` |
| 5 november 2026 | niet genoemd (QA) | waarneming | Drie regels van 1000 minuten op één dag gingen erdoor; daarna de grens van 24 uur per dag | `uren.mjs:62` |
| 11 november 2026 | Dennie | gezegd | "Maak t menu makkelijker om nieuwe uren in te vullen" | `app.js:906` |
| 11 november 2026 | niet genoemd | regel | Na drie foute uren van de automaat op 9 november 2026: de automaat schrijft alleen zeker en met dezelfde filters als de voorstellen | `uren.mjs:530-531`; `migraties/1153-uur-bron-agenda.sql:1-3` |
| 13 november 2026 | Edwin (gevraagd), Dennie (besluit) | gevraagd en besluit | De export van uren per project voor Excel; de projectleider mag het eigen project zien: "Ja, eigen project" | `urenapp/routes.mjs:10-11`; `urenapp/routes.mjs:205-206` |
| 16 november 2026 | Dennie | gezegd en besluit | "automatisch te vragen hoe we erheen zijn gegaan (en of we naar huis zijn gegaan of overnacht hebben)"; "Ja, volgens advies"; "eerst alleen jij, daarna het team" | `migraties/1185-reisrij.sql:1-2`; `migraties/1185-reisrij.sql:25`; `urenapp/routes.mjs:49` |
| 16 november 2026 | Dennie | gezegd | "waarom staan deze opties hier en niet in een opties tab?" | `urenapp/urenapp.js:649` |
| 17 november 2026 | Dennie | gezegd en besluit | "Ik zou graag feedback willen geven op de uren en dat zij dat dan zien"; "Volgens advies." | `migraties/1201-uren-opmerking.sql:1-2`; `uren.mjs:779` |
| 17 november 2026 | Dennie | gezegd | "T dzt portaal moet wel offline ook werken" | `migraties/1188-uren-offline.sql:1`; `urenapp/offline.js:2` |
| 17 november 2026 | Dennie | gezegd | "Voor beurzen heb ik nog geen optie" `[alleen documentatie]` | `CLAUDE.md` (Uren-app: Instellingen en de reisrij) |
| 18 november 2026 | Dennie | gezegd | "1.5 uur voor en 1.5 uur na als reistijd"; "dingen zonder tijd op de tijdlijn kunnen zetten" | `urenapp/logica.js:205`; `urenapp/logica.js:100` |
| 19 november 2026 | Jakub | gezegd (test) | Vervoer als eigen kolom in de CSV van het rapport | `urenapp/routes.mjs:275` |
| 30 november 2026 | Jona (gevraagd), Dennie (besluit) | gevraagd en besluit | Meldingen 33 en 34: agenda koppelen vanaf het portaal; de terugkeer loopt via `app.` | `uren.mjs:1015-1016`; `CLAUDE.md` (Het maatje is weg, agenda koppelen op Instellingen) |
| 2 december 2026 | Dennie | gezegd | "miss agenda view van google agenda overnemen?"; op de schets "Ja, bouwen" | `urenapp/urenapp.js:492-493`; `urenapp/urenapp.html:92` |
| 18 december 2026 | Losseny (gevraagd), Dennie (besluit) | gevraagd en besluit | Portaalfeedback 36; "Volgens advies: uren aan een PRO- of SER-nummer hangen, met totaal per taak, vóór 1 januari"; voor de WBSO-urenregistratie vanaf 1 januari 2027 | `migraties/1520-uren-per-taak.sql:1-2` |
| 19 december 2026 | Dennie | besluit | Command naar het portaal: Beoordelen en Overzicht sturen door naar `/urenapp#rapport` `[alleen documentatie]` voor het citaat; de doorverwijzing staat in de code | `CLAUDE.md` (Command naar het portaal); `app.js:121-122` |
