---
name: code-ontleden
description: Ontleed een bestaande codebase helemaal en breng alle functionaliteiten in kaart, per module en per functionaliteit, met bij elke bewering een vindplaats in de code. Gebruik dit bij "ontleed de code van <project>", "breng alle functionaliteiten van <project> in kaart", "bereid <project> voor op v2", "ik wil weten wat <project> nu allemaal doet", of als er een nieuwe versie of een overname van een systeem wordt voorbereid. Beschrijft alleen wat de code doet (geen oordeel, geen ontwerp, geen oplossingen). Met een bestand per stap, het sjabloon voor een module, de opdracht voor de schrijvers, het werkscript en vijf scripts als sjabloon. Gebaseerd op het ontleden van DZT-portaal v1 op 20 en 21 december 2026; bedoeld om ook Neryx mee voor te bereiden.
---

# Code ontleden

Volg altijd `CLAUDE.md`. Het uitgewerkte voorbeeld staat in `development/dzt-portal-v2/v1/` (begin bij `v1.md`).

**Waarom deze skill bestaat:** besluit Losseny, 21 december 2026: *"eerst wil ik een skill hebben deze ontledening proces dat we
hebben gedaan"* en *"maak de ontleding skill zo gedetailleerd mogelijk want ik ga het gebruiken om neryx ook voor te beriden naar v2"*.

## Wat het oplevert

Per project een map met:

| Map | Wat |
|---|---|
| `aanpak/` | de werkwijze, het sjabloon voor een module en de indeling |
| `inventaris/` | kale lijsten uit de code: routes, tabellen, taken, flags, rechten, schermen, koppelingen, toetsen |
| `modules/` | een map per domein, daarin een map per module, daarin een bestand per functionaliteit en per onderwerp |
| `index/` | alle functionaliteiten op een rij, per domein |
| `controle/` | de uitkomst van de mechanische controles en het nalopen van de indeling |
| `scripts/` | de scripts waarmee alles opnieuw te maken is |

Het hoofdbestand van de map houdt de stand, de besluiten, het plan, de open vragen en het logboek bij.

## De stappen

Zeg bij elke stap eerst waar je in het plan bent, wat je doet en wat je ermee bereikt. Lees het bestand van de stap voor je begint.

| Stap | Wat je doet | Klaar als | Bestand |
|---|---|---|---|
| 1. Voorbereiden | Kijken zonder te schrijven, de aanpak voorleggen en vijf vragen stellen | Losseny heeft geantwoord en het hoofdbestand staat | [01-voorbereiden.md](stappen/01-voorbereiden.md) |
| 2. Meetpunt | Eén commit kiezen en een eigen kopie maken | De kopie staat op de commit | [02-meetpunt.md](stappen/02-meetpunt.md) |
| 3. Inventaris | Met een script kale lijsten uit de code halen | De lijsten staan in `inventaris/` | [03-inventaris.md](stappen/03-inventaris.md) |
| 4. Indeling | Elk bestand aan precies één module toewijzen | Het script meldt 0 fouten en Losseny is akkoord | [04-indeling.md](stappen/04-indeling.md) |
| 5. Sjabloon en proef | Eén module laten schrijven, zelf nalopen en voorleggen | Losseny heeft de proef goedgekeurd | [05-sjabloon-en-proef.md](stappen/05-sjabloon-en-proef.md) |
| 6. Schrijven | De overige modules laten schrijven, in kleine groepen | Elke module heeft een hoofdbestand en functionaliteiten | [06-schrijven.md](stappen/06-schrijven.md) |
| 7. Controle | Opbouw, vindplaatsen, routes, tabellen, taken en taal nagaan | De uitkomst staat in `controle/` | [07-controle.md](stappen/07-controle.md) |
| 8. Index | Eén lijst van alle functionaliteiten maken | `index/` staat er | [08-index.md](stappen/08-index.md) |
| 9. Meldingen en verplaatsen | De meldingen over de indeling nalopen, voorleggen, doorvoeren en beschrijven | Losseny heeft besloten en alles is beschreven | [09-meldingen-en-verplaatsen.md](stappen/09-meldingen-en-verplaatsen.md) |
| 10. Afronden | De mappen op hun plek, het eindverslag, samenvoegen | Alles staat in `main` op het woord van Losseny | [10-afronden.md](stappen/10-afronden.md) |

Niet meer doen: het onderzoek tot op functie en bestand dat hierna zou volgen. Dat is bij het portaal vervallen (besluit Losseny,
21 december 2026). De secties "Ingangen voor het vervolgonderzoek" in het sjabloon zijn blijven staan; vraag bij een nieuw project
of ze erin moeten.

## Wat er in deze map staat

| Bestand | Wat |
|---|---|
| [sjabloon-module.md](sjabloon-module.md) | Het sjabloon voor een module: de map, de schrijfregels en de opbouw van elk bestand |
| [opdracht-schrijver.md](opdracht-schrijver.md) | De opdracht voor een schrijver, leesbaar |
| [werkstroom-schrijvers.js](werkstroom-schrijvers.js) | Het werkscript dat de schrijvers in kleine groepen start |
| `scripts/inventaris.py` | Stap 3: de lijsten uit de code. De patronen aanpassen per project |
| `scripts/indeling.py` | Stap 4: de toewijzing (in het script) en de controle erop; maakt `aanpak/indeling.md` en `modules/modules.md` |
| `scripts/controle.py` | Stap 7: de mechanische controle |
| `scripts/index.py` | Stap 8: de index |
| `scripts/steekproef.py` | Stap 7: de steekproef voor de tweede lezer (13 beweringen per domein, vaste startwaarde) |
| `scripts/gebruik.py` | Stap 9: wie gebruikt een bestand, per module |
| `scripts/project.json` | Het meetpunt en de instellingen die de scripts lezen |

Kopieer `scripts/` naar `<map van het project>/scripts/`, vul `project.json` in en draai alles met `python3 -I`. De scripts
rekenen hun paden vanaf de map boven `scripts/`.

## Vaste regels

- **Eerst bespreken, dan beginnen.** Leg de aanpak voor; begin pas na antwoord.
- **De code is alleen lezen.** Niets wijzigen en niets uitvoeren in de repo of in de kopie (geen `npm`, geen `node`, geen
  git-commando dat iets verandert). Lees in een eigen kopie op het meetpunt, nooit in de werkmap.
- **Alleen wat in de code staat.** Elke bewering heeft een vindplaats `bestand:regel`. Markeer `[gecontroleerd]`,
  `[alleen documentatie]` of `[onbekend]`. Geen schattingen, geen oordeel, geen oplossingen bij knelpunten.
- **Een oudere versie is niet af.** Dat iets gebouwd of gerepareerd is, betekent niet dat het probleem is opgelost. Beschrijf wat
  de code doet.
- **De documentatie van het project is bron voor bedoeling en herkomst, geen bewijs** van wat de code doet. Een verschil krijgt een
  eigen bestand met beide vindplaatsen.
- **Niet overnemen:** waarden van geheimen, namen van klanten, persoonsgegevens, e-mailadressen en de inhoud van privé-onderdelen.
  Staat zoiets hard in de code: alleen de vindplaats met "namen niet overgenomen".
- **Geen megabestanden** (`CLAUDE.md` §2): een bestand per functionaliteit en per onderwerp; ook lijsten uit een script verdelen.
- **Aantallen komen uit een script of uit een telling**, nooit uit het hoofd.
- **Een voorstel van Claude is geen besluit.** De indeling, een verplaatsing en het model waarmee geschreven wordt zijn besluiten van
  Losseny. Leg elk besluit vast met datum, wie en het citaat.
- **Git:** werk in een eigen worktree en leg elke afgeronde stap vast. Samenvoegen in `main` alleen op het woord van Losseny, elke
  keer opnieuw vragen; pushen doet hij zelf.

## Wat je altijd eerlijk zegt

- De mechanische controle zegt dat een vindplaats bestaat, niet dat de bewering erbij klopt. Bij het portaal bleek van drie
  beschrijvingen die later opnieuw werden gelezen er één fout, zonder dat de controle het zag.
- Wat je zelf in de code hebt nagelopen en wat op de zelfcontrole van een schrijver leunt.
- Wat alleen op de koppen is gelezen (bij het portaal: de toetsen) en wat buiten de code ligt (de stand in productie).
- Wat het kostte en wat er misging.

## Wat anders kan zijn bij een ander project

- **Meer repo's** (Neryx): een meetpunt en een kopie per repo; de naam van de repo voor het pad in een vindplaats.
- **Geen webapp:** vervang routes en schermen door de ingangen en uitgangen die het systeem wel heeft
  ([03-inventaris.md](stappen/03-inventaris.md)).
- **Een andere plek:** vraag waar de ontleding moet komen. Voor Neryx staat de analyse voor de roadmap en de WBSO in
  `~/Projects/roadmap` (`CLAUDE.md` §1).
- **Een andere taal dan JavaScript:** `gebruik.py` leest `import`-regels en `inventaris.py` zoekt op patronen van het portaal; pas
  beide aan voor je ze draait.
