# Server: knelpunten

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Waarnemingen, zonder oplossing: wat er te zien is, waar en waarom het een knelpunt kan zijn. Dat v1 iets heeft gebouwd of gerepareerd betekent niet dat het probleem is opgelost. Alles is `[gecontroleerd]` in de code tenzij er iets anders bij staat; of iets in het gebruik een probleem geeft is steeds `[onbekend]`.

## Opbouw van het bestand

1. **Eén bestand draagt alles.** `server.mjs` heeft 2411 regels en importeert uit bijna elke map van de repo (`server.mjs:14-219`). De functie `maakServer` loopt van `server.mjs:459` tot `server.mjs:1692` en bevat de identiteit, de eigen routes, de routetabel, de tabel van statische bestanden en de hele afhandeling van een verzoek. Het opstartblok loopt van `server.mjs:1694` tot `server.mjs:2411`. Een wijziging in bijna elke module raakt dit bestand.
2. **Routes van andere modules staan in `server.mjs`.** De kernroutes van uren (`server.mjs:698-743`), accounts (`server.mjs:751-829`) en stamdata van klanten, projecten en taken (`server.mjs:831-919`) staan tussen de code van de server zelf. De klantkaart en de projecten hebben daarnaast eigen routes in hun modules (`maakKlantRoutes` en `maakProjectRoutes`, `server.mjs:597`, `server.mjs:1050`); of die dezelfde tabellen schrijven als `server.mjs:831-913` is niet gelezen `[onbekend]`.
3. **De controle op de eigenaar komt uit een privémodule.** `isFitEigenaar` uit `fit/routes.mjs` wordt in heel `server.mjs` gebruikt als de vraag "is dit de eigenaar" (`server.mjs:71`, `server.mjs:656-673`, `server.mjs:681`, `server.mjs:1550`). De naam zegt iets anders dan het gebruik.
4. **De eigenaar staat hard in de code.** Eén e-mailadres als constante (`server.mjs:316`) en een naam bij het invoegen van het account bij elke start (`server.mjs:1705`); namen niet overgenomen. Het adres van het agent-account staat er ook (`server.mjs:375`). Een tweede eigenaar of een ander adres vraagt een wijziging van de code.

## Lijsten die met de hand worden bijgehouden

5. **Een nieuwe route moet in meerdere lijsten.** Welke paden op een adres of voor een rol bestaan staat in lange patronen en lijsten: `LEARNING_PAD` (`server.mjs:233`), `UREN_PAD` (`server.mjs:239`), `WERK_PAD` (`server.mjs:250`), `SALES_PAD` (`server.mjs:256`), `PORTAAL_PAD` (`server.mjs:267`), `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:281-308`), `STAGIAIR_ROUTES` (`server.mjs:327-336`), `PARTNER_ROUTES` (`server.mjs:341-343`), `MARKETING_ROUTES` (`server.mjs:348-349`), `KLANT_ROUTES` (`server.mjs:357`), `AGENT_ROUTES` (`server.mjs:380-388`). Wat ontbreekt geeft 404. Het commentaar legt zelf drie keer vast dat een pad was vergeten en op het portaal 404 gaf (`server.mjs:286`, `server.mjs:289`, `server.mjs:303`). `docs/FRONTEND_BACKEND_CONTRACT.md:79-80` beschrijft dit als werk bij elk nieuw scherm.
6. **De paden zonder bon zijn een losse lijst.** `ZONDER_BON` (`server.mjs:1116`) en het patroon in `muteer` (`server.mjs:1137`) bepalen welk antwoord niet in `command_receipt` komt. Een nieuwe route met een privé-antwoord die er niet in staat, laat zijn antwoord 90 dagen in de bon staan (`achtergrond.mjs:271`). Het commentaar noemt een geval waar dit bij een review is gevonden: het ontsleutelde wachtwoord (`server.mjs:1136`).
7. **De grens op de body is één regel met alle uitzonderingen.** Welke route een grotere body mag sturen staat in één geneste uitdrukking met paden en getallen (`server.mjs:1621`). De grens van een route staat daardoor niet bij de route.
8. **Elk statisch bestand vraagt een regel.** `STATISCH` (`server.mjs:1187-1246`) en de sets per rol (`server.mjs:345`, `server.mjs:351`, `server.mjs:361`, `server.mjs:366`) worden met de hand bijgehouden; een aantal pagina's wordt daarbuiten met een eigen regel geserveerd (`server.mjs:1352-1381`, `server.mjs:1495`, `server.mjs:1518-1519`), zodat `inventaris/schermen.md` daar "geen pad gevonden" meldt.

## De router

9. **De router kent één vorm van pad.** Het patroon is `/api/<kleine letters>`, optioneel `/<id van hooguit negen cijfers>` en optioneel `/<kleine letters>` (`server.mjs:1616`). Alles wat anders is gevormd (een uuid, twee niveaus, een open verbinding, ruwe bytes) wordt voor de router met een eigen `if` afgehandeld (`server.mjs:1294-1481`, `server.mjs:1591-1615`). Die verzoeken lopen buiten de mutatielaag en regelen CSRF, grens op de body en fouten elk zelf.
10. **Eén uitzondering staat in de router zelf.** `GET /api/rapport` met `csv` wordt in de router afgevangen voor de route wordt aangeroepen (`server.mjs:1624-1633`); het gedrag van die route staat daardoor op twee plekken (`server.mjs:732-743`).
11. **Een verzoek dat geen route vindt, weet niet waarom.** Onbekend pad, verkeerde host, verkeerde rol en een niet-ingerichte vlag geven hetzelfde antwoord 404 `onbekend`. Dat is bewust (`docs/FRONTEND_BACKEND_CONTRACT.md`, de tabel met codes), maar van een 404 komt geen regel in het log; het `catch`-blok logt alleen een onverwachte fout (`server.mjs:1658`). Of dat het zoeken naar een fout zwaarder maakt is `[onbekend]`.

## Gelijktijdigheid en geheugen

12. **De grens van drie mutaties is niet meegegroeid met de pool.** De grens is gekozen bij een pool van vijf; de pool is nu 15 en het commentaar zegt dat de grens dan mee mag (`server.mjs:1117-1120`, `server.mjs:1127`, `server.mjs:1707`). Een vierde wijzigend verzoek wacht hooguit 60.000 ms en krijgt dan 503 (`server.mjs:1129`). Zie ook [verschillen](verschillen-documentatie-en-code.md) nummer 6.
13. **Stand in het geheugen van één proces.** De teller van pogingen per IP (`server.mjs:1265`), de rij van mutaties (`server.mjs:1124`), de bestanden (`server.mjs:470`) en de teller van het schaduwslot (`server.mjs:484`) leven in het proces. Na een herstart is de teller van pogingen leeg. Het commentaar zegt zelf dat dit bij meer dan één proces naar de database moet (`server.mjs:1260`).
14. **De nette afsluiting loopt volgens het commentaar niet in productie.** De taak stoppen en `herstart.mjs` doden het proces op Windows zonder sein (`server.mjs:1777-1779`); productie draait als Windows-taak (`docs/ARCHITECTURE.md:22-23`). Lopende mutaties krijgen dan geen tijd om uit te lopen en de stand van de achtergrondtaken wordt niet bewaard via dit pad. Of en hoe vaak dat iets kost is `[onbekend]`.

## Starten

15. **Migreren hoort bij elke start.** De server past bij het starten alle nieuwe migraties toe (`server.mjs:1701-1703`). Een toegepaste migratie die op schijf is veranderd, breekt de start af (`db.mjs:107`); een migratie die mislukt ook (`db.mjs:119`). Een fout in een migratie is daarmee een server die niet opkomt. Een teruggaand script bestaat pas vanaf migratie 1190 en alleen voor de laatst toegepaste migratie (`db.mjs:64-66`, `db.mjs:78`).
16. **Het opstartblok is niet getoetst.** Het loopt alleen bij een echte start (`server.mjs:1694`). De 85 aanmeldingen van taken, met vlaggen, tijdstippen en voorwaarden in de aanroep zelf (bijvoorbeeld `server.mjs:1820-1825`), komen in geen toets voor. Dat geldt ook voor het deel dat alleen zonder `UREN_PG` loopt (`server.mjs:2262`). Zie [toetsen](toetsen.md).
17. **De achtergrondtaken staan niet bij hun module.** Naam, interval en de voorwaarden van een ronde staan in `server.mjs`, de ronde zelf in de module ([achtergrondtaken](achtergrondtaken.md)). Wie een module leest, ziet niet wanneer zijn ronde loopt.

## Toegang

18. **Lokaal is de eigenaar.** Elk verzoek op `127.0.0.1:8096` of `localhost:8096` zonder Cloudflare-koppen krijgt de identiteit van de eigenaar (`server.mjs:426`) en valt buiten het tweede slot (`server.mjs:1517`, `server.mjs:1511-1513`). De server gebruikt dat zelf voor een verzoek aan zijn eigen adres (`server.mjs:1807-1813`). Elk proces op de machine dat de poort bereikt heeft daarmee alle rechten van de eigenaar. Welke processen dat in productie zijn is `[onbekend]`.
19. **Geldrechten hangen aan één e-mailadres.** De rol geeft het recht, maar `gebruiker()` haalt elk recht dat begint met `geld.`, `bank.`, `factuur.` of `tarief.` weg bij iedereen behalve de eigenaar (`server.mjs:322`, `server.mjs:524`). Wat in `rol_permissie` staat is voor die rechten dus niet wat een account krijgt; het scherm Accounts toont de modules van de rol (`server.mjs:544`).
20. **Twee keuringen voor een e-mailadres.** De accounts gebruiken een eigen patroon (`server.mjs:754`, `server.mjs:766`); `hulp.mjs` heeft `isEmail` met strengere regels (`hulp.mjs:36`).
21. **Oude adressen blijven open.** `PUBLIEK_OUD` en `URENMCP_OUD` blijven werken "tot iedereen is overgezet" (`server.mjs:224-227`, `server.mjs:271-273`). Een einddatum staat niet in de code. De teller per adres is gemaakt om te zien welke adressen nog gebruikt worden (`adresteller.mjs:1-2`).

## Routes

22. **`GET /api/audit` heeft geen scherm.** De route bestaat en is getoetst (`server.mjs:744-750`, `toets.mjs:357`), maar geen scherm roept hem aan (SRV-31).
23. **Een taak kan alleen worden aangemaakt.** `POST /api/taken` (`server.mjs:914-919`); een route om een taak te hernoemen of op inactief te zetten is niet gevonden. Zie [verschillen](verschillen-documentatie-en-code.md) nummer 14.
24. **`GET /api/lijsten` geeft alles in één keer.** Alle klanten, projecten, taken en koppelingen tussen project en taak, ook de niet-actieve, zonder grens of pagina's (`server.mjs:529-532`); voor wie het recht heeft ook alle accounts met een telling van sessies per account (`server.mjs:534-537`). De route wordt door elke schil bij het starten gebruikt. Hoe groot het antwoord in productie is, is `[onbekend]`.
25. **`GET /api/ik` leest veel vlaggen per aanroep.** De route doet per veld een eigen vraag aan `feature_flag` en roept daarnaast functies van andere modules aan (`magVraag`, `bordAan`, `magMarketing`, `jedag.magTeam`, `inLearning`) (`server.mjs:654-678`). Elke schil vraagt hem bij het starten. De last in productie is `[onbekend]`.

## Het pakket

26. **Windows en één machine.** De scripts `taak` en `taak-uit` roepen PowerShell aan (`package.json:27-28`); het script `kit:installeer` bevat een pad in de thuismap van één gebruiker (`package.json:29`, namen niet overgenomen). `docs/ARCHITECTURE.md:22` noemt het portaal Windows-gebonden.
27. **De naam loopt achter.** Het pakket heet `dzt-uren` (`package.json:2`) en de server noemt zich in foutteksten en bij de start "DZT Uren" (`server.mjs:1299`, `server.mjs:1509`, `server.mjs:1792`), terwijl het sinds 14 oktober 2026 een portaal met meer modules is (`server.mjs:224`).
