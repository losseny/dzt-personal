# Project-documenten: herkomst

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Citaten alleen zoals ze in de bron staan. Een plan buiten de repo (`plannen/...`) is niet gelezen.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 8 november 2026 | Dennie | gevraagd | *"Ik wil graag in portal in het project een documentatie sectie met alle cameras, locaties, beugels, IP, Models en credentials. Met link naar fotos en documenten."* | `migraties/1138-projectdoc.sql:1-2` |
| 8 november 2026 | Dennie | besluit | *"Ja partner rol met project portaal"*: een partner ziet alleen de projecten waaraan hij gekoppeld is, met de documentatie | `server.mjs:338-340` |
| 9 november 2026 | Dennie | gevraagd | Foto's en installatie-instructies per camera en een installatierapport *"in dzt style"* | `migraties/1143-projectdoc-foto.sql:1-3` |
| 9 november 2026 | Dennie | gevraagd | *"als ik er op klik wil ik een soort spelerprofiel van die camera. met model, foto van model, MAC alle details"* | `migraties/1144-projectdoc-modelfoto.sql:1-2` |
| 9 november 2026 | Dennie | gevraagd | *"elke hardware moet een soort speler pagina worden met ook geschiedenis van failures"* | `werk/scherm.js:3026` |
| 10 november 2026 | Dennie | gevraagd | Tekeningen uploaden en *"een live drawing kunnen zien / genereren, een soort monitoring"* | `migraties/1145-projectdoc-tekening.sql:1-2` |
| 10 november 2026 | Dennie | gevraagd | Groepen per soort inklappen: *"categorieën minimaliseren ... groepen Camera's, Servers, Clients"* | `werk/scherm.js:2363` |
| 10 november 2026 | Dennie | gevraagd | *"direct een foto kan maken"* | `werk/scherm.js:3174` |
| 11 november 2026 | Dennie | gevraagd | *"we moeten sowieso offline kunnen werken, vooral fotos maken, notes maken en documentatie aanpassen"* | `werk/offline.js:2` |
| 17 november 2026 | Dennie | gevraagd | Inloggen op afstand: *"de manier hoe je moet inloggen. Staat hij op TeamViewer of is het RDP of Zscaler ... bij elke klant helder"* | `werk/projectdoc.mjs:14`, `migraties/1197-projectdoc-toegang.sql:1-2` |
| 17 november 2026 | Dennie | besluit | Weghalen alleen door de eigenaar: *"alles verwijderen ... kan niemand anders dan ik"* | `werk/projectdoc.mjs:161` |
| 17 november 2026 | Dennie | besluit | Documenten per project: *"1 ja maar bouw alvast de bestanden opslag"*, *"4 ja"*, *"10. Ja en ruimere lees"* | `migraties/1191-documenten.sql:1-2` |
| 17 november 2026 | Dennie | gezegd | Over de indeling van het scherm: *"nog niet helemaal dol op de layout"* | `werk/scherm.js:2352` |
| 18 november 2026 | Dennie | besluit | *"passwords moeten dan encrypted staan maar voor de rest mogen ze ook zien hoeveel storingen, of die ooit vervangen is"*; gekozen *"Rij = plek, plus vervanghistorie"* en *"Alleen gemarkeerde logins, na code"* | `migraties/1220-projectdoc-plekken.sql:1-3` |
| 19 november 2026 | Dennie | gevraagd | Engineering: *"kunnen we al engineering tekening maken ... dat we dat zelf bouwen op basis van documentatie / sheets?"* en *"ik wil dat niet met een python script moeten doen, vanaf de interface"* | `migraties/1226-projectdoc-engineering.sql:1-2` |
| 19 november 2026 | Dennie | besluit | Eén kabellijst: *"Ja, volgens advies"* | `migraties/1228-projectdoc-kabel.sql:1-2` |
| 19 november 2026 | `[onbekend]` | regel | De partner leest de engineering alleen; een kabel weghalen alleen de eigenaar ("K2/K3 van 19 nov") | `werk/projectdoc.mjs:154`, `werk/projectdoc.mjs:597-598` |
| 20 november 2026 | Mahir, Dennie | gevraagd, besluit | Mahir wilde de aftekenlijst als PDF en het rapport in één keer compleet; Dennie: *"voeg knoppen en functies samen als het kan"* en *"Ja, volgens advies"* | `CLAUDE.md:3227-3228` (`[alleen documentatie]`), `werk/projectdoc-rapport.mjs:4-5` |
| 20 november 2026 | Dennie | gevraagd | *"maak dat rapport in dzt-style"* | `werk/projectdoc-rapport.mjs:6` |
| 20 november 2026 | `[onbekend]` | regel | Veldwerk fase A: geen IP, toegangsregels of kabels op het toestel | `werk/offline.js:24`, `werk/offline.js:50` |
| 21 november 2026 | `[onbekend]` | regel | Eén plek voor offertes: een nieuwe offerte gaat naar Sales, niet als los document | `documenten/routes.mjs:94` |
| 27 november 2026 | Dennie | gezegd | *"fix dus eerst t klanten portaal zodat t klopt met wat er echt staat"*: de vlag Neryx bewaakt dit apparaat | `migraties/1319-mijndzt-klopt.sql:1-2`, `werk/projectdoc.mjs:77-78` |
| 2 december 2026 | Dennie | gevraagd | *"een betere manier om het inloggen weer te geven want dit is echt niet duidelijk"* | `werk/scherm.js:2605` |
| 4 december 2026 | Dennie | gevraagd | *"pas dan ook de camera documentatie aan naar geinstalleerd"* | `werk/projectdoc.mjs:18`, `migraties/1359-project-alias-doc-geinstalleerd.sql:4` |
| 10 december 2026 | Dennie | gevraagd | *"kan je automatisch bij het aanmaken van een project de juiste mappen en templates bouwen?"* en *"elk nieuw project"* | `docmap/docmap.mjs:2`, `migraties/1400-project-docmap.sql:1-2` |
| 12 december 2026 | Dennie | besluit | Documentatie per plek: de sheet van een klant gaf overzicht, het portaal niet; *"volgens advies"* (naam van de klant niet overgenomen) | `migraties/1420-projectdoc-punten.sql:1-2` |
| 12 december 2026 | Losseny | gevraagd | *"de vorige waarde na een wijziging"*: elke wijziging bewaart de vorige waarden | `migraties/1420-projectdoc-punten.sql:3`, `werk/scherm.js:2546` |
| 12 december 2026 | Dennie | gevraagd | *"een extra hardware groep kunnen aanmaken"* | `migraties/1420-projectdoc-punten.sql:23`, `werk/scherm.js:2485` |
| 12 december 2026 | Dennie | gevraagd | In lagen: *"een tegel voor de camera's ... als je die tegel openmaakt een voetbalmanager-stijl database ... daarop klikken een spelerprofiel"* | `werk/scherm.js:2345-2346` |
| 12 december 2026 | Dennie | gevraagd | Rapport per sectie: *"dat je per sectie precies ziet wat erin zit"* | `werk/projectdoc.mjs:780` |
| 12 december 2026 | Dennie | besluit | Neryx moet *"weten wat er op zo'n netwerk zit. Het ook automatisch kan uploaden of kan updaten"*; gekozen *"Vanzelf als regel"*, *"Met geschiedenis"* | `migraties/1425-neryx-documentatie.sql:1-2`, `neryx/doc.mjs:2` |
| 12 december 2026 | Dennie | gevraagd | Documentatie via Claude: *"als ik tegen Claude praat, nee ik wil het zo ... dat hij het dan makkelijk kan omzetten"* | `urenmcp/mcp.mjs:750` |
| 12 december 2026 | `[onbekend]` | regel | Meldingen zonder documentatie koppelen | `werk/projectdoc.mjs:270`, `werk/scherm.js:2465` |
| 13 december 2026 | Losseny en Dennie | besluit | Het portaal is leidend voor tekst en gegevens, Drive alleen voor bestanden: de documentatiemap zonder werklijst-sheet | `docmap/docmap.mjs:6-8` |
| 14 december 2026 | Dennie | gevraagd | Verbindingen: *"Miss in de portal bouwen en meten?"* en *"Je kan toch in de browser de sessie doen met end session knop"* | `migraties/1465-toegang-verbinding.sql:1-3`, `werk/projectdoc.mjs:403` |
| 14 december 2026 | Dennie | besluit | De knop Verbind voor RustDesk: *"Ja, bouwen"* | `CLAUDE.md:3776` (`[alleen documentatie]`), `werk/scherm.js:2584-2588` |
| 20 december 2026 | `[onbekend]` | regel | Verbeterpunt 20: de keuring van wat Neryx stuurt | `neryx/doc.mjs:25-26`, `CLAUDE.md:23-24` |
