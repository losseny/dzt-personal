# Facturen: herkomst

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Namen van klanten in de bronnen zijn niet overgenomen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | Dennie | besluit | Harvest uitfaseren; overstap op 1 januari 2027; Harvest maakt 2026 af; het nieuwe systeem begint bij 202701 | `CLAUDE.md:34-39`, kop "Besluiten van Dennie (12 oktober 2026)" |
| 13 oktober 2026 | Dennie | besluit | Geen Exact-koppeling: route C (het portaal maakt factuur, PDF en CSV; betalingen komen in Exact via de bankimport) | `docs/module-6-facturen-opdracht.md:3`, `migraties/015-factuur-mail-betaling.sql:1-3`, `CLAUDE.md:40` |
| 13 oktober 2026 | Dennie | gezegd | "bouw alles waar ik niet voor nodig ben" (route C gebouwd) | `docs/module-6-facturen-opdracht.md:8` |
| 13 oktober 2026 | Dennie | besluit | Module 6 voorbereiden vóór de modules 2 tot en met 5, vanwege de overstapdatum | `docs/module-6-facturen-opdracht.md:70` |
| 13 oktober 2026 | [onbekend] | regel | Kantoor leest conceptfacturen zonder bedragen (afspraak met de uren-sessie) | `facturen.mjs:705` |
| 14 oktober 2026 | [onbekend] | regel | Factuurtaal per klant, mee in de snapshot | `migraties/026-klant-taal.sql:1-2` |
| 15 oktober 2026 | Dennie | besluit | Uren en Care van vóór 2027 factureert Harvest (`UREN_VANAF`); ritten en bonnen van 2026 wel | `CLAUDE.md:284-285`, `facturen.mjs:85-86` |
| 15 oktober 2026 | [onbekend] | waarneming | Geldfixes uit review r2 (gedeeltelijke credit, slot bij uitgifte, CSV) | `toets.mjs:2889` |
| 21 oktober 2026 | Dennie | besluit | Geld als tabblad op Facturen | `sales/schermen.js:991` |
| 25 oktober 2026 | Dennie | besluit | De Exact-module helemaal weg; `overdracht_status` blijft handmatig | `CLAUDE.md:1130-1136` |
| 27 oktober 2026 | Dennie | gevraagd | "een optie in facturen om een proforma te maken" | `facturen.mjs:553`, `factuur_pdf.mjs:7` |
| 28 oktober 2026 | Dennie | gevraagd | "Kan je maken dattie verstuurd kan worden via gmail concept" (pro forma) | `facturen.mjs:631` |
| 29 oktober 2026 | Dennie | besluit | Termijnfacturen volgens het betalingsschema; bij akkoord staan alle termijnfacturen als concept klaar | `migraties/1013-termijnen-en-verwijderen.sql:1-5`, `facturen.mjs:335` |
| 31 oktober 2026 | [onbekend] | besluit | Het briefhoofd van de offerte (keuze 11) op de factuur | `factuur_pdf.mjs:2-3`, `factuur_pdf.mjs:68-69` |
| 23 november 2026 | Dennie | besluit | Juridische naam en KvK verplicht bij uitgeven ("Ja" op het voorstel) | `migraties/1284-juridische-naam.sql:1-2`, `facturen.mjs:513-514` |
| 24 november 2026 | [onbekend] | regel | Reisuren binnen een reisbudget nooit apart op de factuur | `facturen.mjs:175` |
| 25 november 2026 | Dennie | besluit | "alles wat betreft geld is alleen voor mijn ogen"; op de vraag wie nog: "Alleen ik" | `server.mjs:320`, `CLAUDE.md:481` |
| 27 november 2026 | Dennie | besluit | "we gaan vanaf morgen over": uitgeven uit het portaal vanaf 28 november 2026; uren en Care vanaf dezelfde dag | `facturen.mjs:62`, `facturen.mjs:85-86` |
| 27 november 2026 | Dennie | gevraagd | De reeks uit Harvest halen en de facturen in het portaal importeren; één doorlopende teller | `migraties/1317-harvest-facturen.sql:1-6` |
| 1 december 2026 | Dennie | besluit | Indeling Geld: Overzicht, verkoop, inkoop, AMEX en analyse als tabs | `sales/schermen.js:993-994` |
| 2 december 2026 | [onbekend] | regel | Een vaste factuurmail per klant gaat voor als ontvanger (na een verzoek van een klant) | `migraties/1334-klant-factuur-email.sql:1-2`, `facturen.mjs:307` |
| 3 december 2026 | Dennie | besluit | Een factuur uit een PO pas na zijn Ja ("ga verder met punt 4") | `migraties/1338-po-factuurvoorstel.sql:1-3` |
| 3 december 2026 | Dennie | besluit | Annuleren met een reden ("ga verder met punt 5") | `migraties/1339-factuur-annuleer-reden.sql:1-2` |
| 3 december 2026 | Dennie | gezegd | "het mag wel meer richting harvest op"; Facturen als één overzicht | `sales/schermen.js:1318`, `CLAUDE.md:292` |
| 3 december 2026 | Dennie | gezegd | "als het al verstuurd is, hoeft er geen concept te zijn" (lijkt dubbel) | `CLAUDE.md:298`, `facturen.mjs:27` |
| 4 december 2026 | Dennie | gezegd | "ja bouw maar, ik ruim wel op. zorg vooral voor overzicht" (waarschuwingen) | `facturen.mjs:42` |
| 4 december 2026 | Dennie | gezegd | "overzichtelijk en simpel ... in fm27 database style" en "makkelijk aanpasbaar naar betaald zetten" | `CLAUDE.md:312` |
| 4 december 2026 | Dennie | besluit | Harvest-facturen in het portaal op betaald zetten ("zet ze in het portaal gewoon op betaald") | `migraties/1375-harvest-betaald-portaal.sql:1-3`, `facturen.mjs:589` |
| 4 december 2026 | Dennie | gevraagd | Een betaald gezette factuur automatisch naar het verkoopadres van Exact | `migraties/1375-harvest-betaald-portaal.sql:6-9` |
| 4 december 2026 | [onbekend] | regel | Keuzelijst bij Aan, een regel zonder AI | `facturen.mjs:312-313` |
| 4 december 2026 | [onbekend] | regel | Versturen vanuit Facturen via de route van de conceptenstapel | `sales/schermen.js:2065-2070` |
| 8 december 2026 | Dennie | gezegd | "ik kan de klant ook niet makkelijk aanpassen in de facturen" | `facturen.mjs:379`, `sales/schermen.js:2071` |
| 8 december 2026 | Dennie | gevraagd | Ook een vrije regel die Claude erin zette aanpassen | `facturen.mjs:424` |
| 8 december 2026 | [onbekend] | regel | Na Uitgeven meteen het mailvenster | `sales/schermen.js:1961` |
| 14 december 2026 | [onbekend] | waarneming | Factureerbare uren die niet goedgekeurd waren, stonden nergens; daarom in de ochtendbriefing | `facturen.mjs:692-695` |
| 16 december 2026 | Dennie | besluit | "ook even dat jij het wel mag doen voortaan": factuurconcepten via Claude, alleen de eigenaar, begint uit | `migraties/1505-mcp-factuur.sql:1-4` |
| 20 december 2026 | [onbekend] | regel | Lichte back-up van de factuurtabellen na Uitgeven (verbeterpunt 8) | `CLAUDE.md:181-183`, `facturen.mjs:548` |
