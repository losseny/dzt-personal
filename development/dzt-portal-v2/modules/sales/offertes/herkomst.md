# Offertes: herkomst

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alleen wat in de code, de migraties of de gelezen secties van `CLAUDE.md` en `docs/` staat. Een citaat staat er alleen als het in de bron staat.
Klantnamen uit de bronnen zijn weggelaten.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | Dennie | besluit | Notion is de schrijver van sales; een offerte hangt aan een klant en eventueel aan een Notion-deal | `sales.mjs:2-3` |
| 12 oktober 2026 | `[onbekend]` | regel | De offertekit is een kopie uit Drive; `kit/` en `assets/` pas je niet aan, het beheer loopt via Dennie | `offertekit/HERKOMST.md:3`, `offertekit/HERKOMST.md:11` |
| 13 oktober 2026 | Dennie | besluit | Offerte als concept in Gmail; het portaal verstuurt niets | `migraties/014-offerte-mail.sql:1`, `sales.mjs:1209` |
| 13 oktober 2026 | Dennie | gevraagd | Een productdatabase voor offertes; aanvullen per offerte | `migraties/013-producten.sql:1`, `producten.mjs:61` |
| 13 oktober 2026 | `[onbekend]` (afspraak met de uren-sessie) | regel | `openOffertes` voor het Kantoor, alleen lezen, zonder bedragen | `sales.mjs:1242` |
| 14 oktober 2026 | Dennie | gevraagd | "een calculatie tool om offertes makkelijker te maken als we Care of Neryx verkopen" | `rekenaar.js:1-2` |
| 14 oktober 2026 | Dennie | besluit | Geen betaal- en garantietekst bij Care en NERYX (`standaard_opmerkingen: false`) | `sales.mjs:947`, `rekenaar.js:153` |
| 15 oktober 2026 | `[onbekend]` | regel | Het offertedossier: de calculator vult het bestaande concept | `sales.mjs:939` |
| 15 oktober 2026 | `[onbekend]` | regel | Het project bij akkoord staat op vaste prijs | `CLAUDE.md:350` (sectie "Sales en offertes") |
| 20 oktober 2026 | Dennie | gevraagd | "wil je in de offerte plek ook importeren maken?", "en koppelen aan klant" | `docs/ontwerp-offerte-import.md:7`, `CLAUDE.md:359-360` |
| 20 oktober 2026 | Dennie | besluit | "koppelen aan klant wil ik dat die automatisch doet"; zeker moet echt zeker zijn (review dezelfde dag) | `sales.mjs:545-546`, `migraties/604-offerte-import-verwijderen.sql:1-2` |
| 20 oktober 2026 | Dennie | gezegd | Over een import zonder bedrag: "hij zegt zie pdf bij deze"; daarop het ene aanbevolen bedrag | `sales.mjs:532` |
| 20 oktober 2026 | `[onbekend]` | besluit | B1 tot B4: het nummer uit de PDF houden, één bedrag of geen, een ja in dezelfde beurt is genoeg, de import maakt nooit een klant | `docs/ontwerp-offerte-import.md:21-28`, `CLAUDE.md:394` |
| 20 oktober 2026 | Dennie | gevraagd | "zoeken in de offertes en filteren en klikken op de klant" | `sales/schermen.js:291` |
| 21 oktober 2026 | Dennie | regel | Feiten voor Wie is DZT; de tekst is een concept tot hij hem keurt | `offerte-lang.mjs:6-8` |
| 26 oktober 2026 | Dennie | besluit | "internet fotos", "foto in regels"; de kit aangepast met zijn akkoord als beheerder | `migraties/981-productmedia.sql:3`, `offertekit/HERKOMST.md:18-21` |
| 27 oktober 2026 | Dennie | besluit | "Notion leidend" en "B.9 uit Notion" voor de catalogus en de opslag | `producten-notion.mjs:2`, `migraties/983-notion-producten.sql:2-3`, `sales.mjs:64` |
| 27 oktober 2026 | Dennie | gevraagd | Een langere offerte met uitleg, tekeningen en Wie is DZT | `offerte-lang.mjs:2`, `migraties/986-offerte-lang.sql:1` |
| 27 oktober 2026 | Dennie | gevraagd | Een wizard Nieuwe offerte, beginnen met het formulier | `sales.mjs:959`, `sales/schermen.js:575` |
| 27 oktober 2026 | Dennie | gevraagd | Offerteconcept uit de mail; "Bouw maar. Maar voorlopig echt voor mij"; "uren moeten erin van mij" | `offerte-uit-mail.mjs:2-4`, `offerte-uit-mail.mjs:11` |
| 27 oktober 2026 | Dennie | besluit | Rekenregels voor het werk (rekensessie) | `offerte-regels.mjs:6-10` |
| 27 oktober 2026 | Dennie | gevraagd | Ter review en leren voor de volgende offerte | `migraties/1000-offerte-review.sql:1-6` |
| 28 oktober 2026 | `[onbekend]` | regel | Eén weg voor de statuswissel in lijst en detail | `offertestatus.js:2-3` |
| 29 oktober 2026 | Dennie | besluit | Betalingsschema per klant, per offerte aan te passen; bij akkoord alle termijnfacturen als concept; "Hou maar op 40 40 20 voor nu" | `termijnen.mjs:2-5`, `termijnen.mjs:14`, `sales.mjs:331` |
| 29 oktober 2026 | Dennie | gevraagd | "Moeten ook ff de algemene voorwaarde automatisch in die offerte hebben" | `voorwaarden/maak.py:3`, `offerte_pdf.py:98-99` |
| 29 oktober 2026 | Dennie | gevraagd | "Offertes ook kunnen verwijderen"; gekozen: alles zonder akkoord of factuur | `sales.mjs:855`, `migraties/1013-termijnen-en-verwijderen.sql:1-5` |
| 29 oktober 2026 | Dennie | gevraagd | Een import terug naar concept kunnen zetten | `migraties/1012-offerte-import-terug.sql:1-2`, `sales.mjs:274` |
| 30 oktober 2026 | Dennie | gevraagd | "dat ik kan selecteren watvoor project het is" bij akkoord | `sales/schermen.js:193` |
| 31 oktober 2026 | Dennie | besluit | Keuze C22: de badge Aanbevolen in donkere tekst op teal | `offertekit/HERKOMST.md:23-25` |
| 11 november 2026 | `[onbekend]` | regel | Importeren uit een Harvest-estimate; de koppeling `offerte_akkoord` op Dennies woord | `migraties/1158-offerte-harvest-estimate.sql:1`, `sales.mjs:1163` |
| 12 november 2026 | `[onbekend]` | regel | Sales op het portaal, alleen voor de eigenaar; de schermen uit `app.js` geknipt | `sales/sales.html:6`, `sales/schermen.js:2` |
| 15 november 2026 | `[onbekend]` | regel | Kansen in DZT; de eigen pipeline (`/api/deals`) weg | `sales.mjs:397`, `sales.mjs:1237` |
| 18 november 2026 | `[onbekend]` | regel | De catalogus leest niet meer uit Notion; Command is de bron | `server.mjs:1946` |
| 19 november 2026 | Dennie | gezegd | "dat contract komt vanuit de offertes": het Care-contract bij akkoord | `sales.mjs:230` |
| 20 november 2026 | `[onbekend]` | regel | Akkoord bevestigen vanuit de webpagina: het besluit van de klant is het bewijs | `sales.mjs:246` |
| 22 november 2026 | `[onbekend]` | regel | Eén kaart: bij akkoord eerst een bestaand project | `sales.mjs:288` |
| 24 november 2026 | Dennie | gevraagd | Offertes als HTML bekijken, PDF alleen als download; "door offertes heen klikken zonder PDF's te openen" | `migraties/1288-offerte-html.sql:1`, `sales/schermen.js:852` |
| 24 november 2026 | Dennie | gevraagd | Een kolom Aantal, hoofdstukken vóór de prijzen en de optietabel met een Aanbevolen-kolom; een import bewerkbaar maken | `migraties/1294-offerte-hoofdstukken.sql:1-2`, `offerte-hoofdstuk.mjs:1`, `sales.mjs:1066` |
| 24 november 2026 | Dennie | gezegd | "een nieuwe versie hoort in dezelfde regel" | `sales.mjs:734` |
| 24 november 2026 | Dennie | gevraagd | Een losse import wordt versie 2 van een bestaande import, "pas na een dry run" (ids en nummers niet overgenomen); daarvoor het beheerscript van OFF-40 | `scripts/offerte-versie-samenvoegen.mjs:2-4` |
| 24 november 2026 | Dennie | gevraagd | "maak er maar meer een dashboard van" (kerncijfers in het detail) | `sales/schermen.js:874` |
| 25 november 2026 | Dennie | gevraagd | Een raming bewerkbaar maken | `migraties/1299-offerte-raming.sql:1-2` |
| 25 november 2026 | `[onbekend]` | besluit | Geldslot: inkoop, leverancier, opslag en prijsregels alleen met `tarief.lezen` | `producten.mjs:266`, `sales.mjs:956` |
| 25 november 2026 | Dennie | besluit | "alles wat betreft geld is alleen voor mijn ogen" | `server.mjs:320` |
| 1 december 2026 | Dennie | besluit | Bouwsteen Care-niveaus en de regel over reactietijden in de review | `sales/schermen.js:59`, `offerte-regels.mjs:70-71` |
| 18 december 2026 | Dennie | besluit | `offerte_akkoord` niet meer voor de koppeling op afstand | `server.mjs:386-387` |
| 19 december 2026 | Dennie | besluit | Akkoord zet alleen de eigenaar (keuze 21, "Alles volgens advies") | `sales.mjs:241-242`, `CLAUDE.md:235-238` |
| 19 december 2026 | Dennie | besluit | MSRP voor licenties en Care Plus | `producten.mjs:65`, `CLAUDE.md:230-234` |
| 19 december 2026 | Dennie | besluit | De productdatabase als regelbasis ("Bouw alles volgens advies") | `migraties/1586-productdatabase.sql:1-2` |
| 19 december 2026 | `[onbekend]` | regel | Het eigen concept via de teamkoppeling; `vulAan` zonder aanvullingen doet niets | `sales.mjs:447-451`, `producten.mjs:194` |
| 19 december 2026 | `[onbekend]` | regel | Leveranciers en contacten als tabel (keuze 11) | `migraties/1587-leveranciers.sql:1` |
| 20 december 2026 | Dennie | besluit | "1 maar alles van command moet naar de portal": offertes lezen op het portaal | `server.mjs:310-311` |
