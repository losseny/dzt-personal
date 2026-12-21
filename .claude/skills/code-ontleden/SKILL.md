---
name: code-ontleden
description: Ontleed een bestaande codebase helemaal en breng alle functionaliteiten in kaart, per module en per functionaliteit, met bij elke bewering een vindplaats in de code. Gebruik dit bij "ontleed de code van <project>", "breng alle functionaliteiten van <project> in kaart", "ik wil weten wat <project> nu allemaal doet", of als er een nieuwe versie of een overname van een systeem wordt voorbereid. Beschrijft alleen wat de code doet: geen oordeel, geen ontwerp, geen oplossingen. Gebaseerd op het ontleden van DZT-portaal v1 op 20 en 21 december 2026.
---

# Code ontleden

Volg altijd `CLAUDE.md`. Voorbeeld van begin tot eind: `development/dzt-portal-v2/v1/` (begin bij `v1.md`; de werkwijze staat in
`aanpak/aanpak.md`, het sjabloon in `aanpak/sjabloon-module.md`).

## Wat het oplevert

Een map per project met: `aanpak/` (werkwijze, sjabloon, indeling), `inventaris/` (kale lijsten uit de code), `modules/` (een map
per domein, daarin een map per module, daarin een bestand per functionaliteit en per onderwerp), `index/` (alle functionaliteiten op
een rij), `controle/` (de uitkomst van de mechanische controles) en `scripts/`. Het hoofdbestand houdt de besluiten, het plan met
de stand, de open vragen en het logboek bij.

## Vaste regels

- **Eerst bespreken, dan beginnen.** Leg de aanpak voor en vraag: het meetpunt, de reikwijdte (alleen beschrijven of ook oordelen),
  de diepte en de plek. Begin pas na antwoord.
- **De code is alleen lezen.** Niets wijzigen, niets uitvoeren (geen `npm`, geen `node`, geen git-commando dat iets verandert).
- **Alleen wat in de code staat.** Elke bewering heeft een vindplaats `bestand:regel`. Markeer `[gecontroleerd]`,
  `[alleen documentatie]` of `[onbekend]`. Geen schattingen, geen oordeel, geen oplossingen bij knelpunten.
- **De documentatie van het project is bron voor bedoeling en herkomst, geen bewijs** van wat de code doet. Een verschil krijgt een
  eigen bestand met beide vindplaatsen.
- **Niet overnemen:** waarden van geheimen, namen van klanten, persoonsgegevens, e-mailadressen en de inhoud van privé-onderdelen.
  Staat zoiets hard in de code: alleen de vindplaats met "namen niet overgenomen".
- **Geen megabestanden** (`CLAUDE.md` §2): een bestand per functionaliteit en per onderwerp; ook lijsten uit een script verdelen.
- **Een voorstel van Claude is geen besluit.** De indeling, een verplaatsing en het model waarmee geschreven wordt zijn besluiten van
  Losseny. Samenvoegen in `main` alleen op zijn woord; pushen doet hij zelf.

## De stappen

Zeg bij elke stap eerst waar je in het plan bent, wat je doet en wat je ermee bereikt.

| Stap | Wat je doet | Klaar als |
|---|---|---|
| 1. Meetpunt | Eén commit kiezen en een eigen kopie maken (`git clone --no-checkout`, dan `checkout --detach <commit>`). De werkmap van het project gaat door; lees daarom nooit daar | De kopie staat op de commit en het hoofdbestand noemt hem |
| 2. Inventaris | Met een script kale lijsten uit de code halen: mappen, routes, tabellen, achtergrondtaken, flags, rechten, schermen, koppelingen, toetsen. Pas de patronen aan op hoe dit project ze schrijft en zet in elke lijst wat het patroon kan missen | De lijsten staan in `inventaris/` en het script weigert op een andere commit |
| 3. Indeling | Elk bestand van de repo aan precies één module toewijzen, in domeinen. Volg het menu van het product, niet alleen de mappen. Verdeel een map die te groot is voor één module per bestand. De toewijzing staat in een script dat ook controleert op niet en dubbel toegewezen | Het script meldt 0 fouten en Losseny heeft de indeling goedgekeurd |
| 4. Sjabloon | Het sjabloon voor een module overnemen uit het voorbeeld en aanpassen aan het project | Het sjabloon staat in `aanpak/` |
| 5. Proef | Eén module van gemiddelde omvang laten schrijven, zelf een steekproef van de vindplaatsen in de code nalopen en aan Losseny voorleggen | Losseny heeft de proef goedgekeurd en het sjabloon is bijgesteld |
| 6. Schrijven | De overige modules laten schrijven, één schrijver per module, met de opdracht uit [opdracht-schrijver.md](opdracht-schrijver.md) | Elke module heeft een hoofdbestand en functionaliteiten |
| 7. Controle | Met een script nagaan: de opbouw per module, elke vindplaats wijst naar een bestaande regel, elke route, tabel en taak uit de code komt in een module voor, taal en gegevens | De uitkomst staat in `controle/` en wat niet klopt is hersteld of gemeld |
| 8. Index | Met een script één lijst van alle functionaliteiten maken, per domein | `index/` staat er |
| 9. Meldingen nalopen | De schrijvers melden wat volgens hen verkeerd is ingedeeld. Deel de meldingen in soorten, loop ze na in de code (wie gebruikt het bestand) en leg per soort een voorstel voor | Losseny heeft besloten en de verplaatsingen zijn doorgevoerd en beschreven |

De scripts van het voorbeeld staan in `development/dzt-portal-v2/v1/scripts/`: `inventaris.py`, `indeling.py`, `controle.py`,
`index.py` en `gebruik.py`. Kopieer ze naar het nieuwe project en pas de patronen en de toewijzing aan; draai ze met `python3 -I`.

## Schrijven met meer schrijvers

- **Vraag het eerst.** Schrijven met meer agents kost veel tokens. Noem wat de proef kostte en vraag of het mag, met welk model en
  hoeveel tegelijk. Bij het portaal: Opus, twee tegelijk (besluit Losseny, 20 december 2026), na een proef met één module.
- **De gebruikslimiet.** Bij acht en bij vier tegelijk brak de limiet het werk af. Werk in kleine groepen, laat de ronde stoppen als
  een hele groep mislukt, en zet in de opdracht dat een schrijver verdergaat op wat er van een afgebroken poging al staat.
- **Schrijvers lezen de berichten van de gebruiker mee.** Een ronde schreef niets omdat de schrijvers een statusvraag als hun
  opdracht lazen. Zet in de opdracht dat een andere vraag van de gebruiker al is afgehandeld en dat zij moeten schrijven.
- **Elke schrijver schrijft alleen in zijn eigen modulemap** en doet geen git. Leg zelf tussentijds vast.
- **Routes en schermen staan vaak buiten de module** (een centraal serverbestand, één groot schermbestand). Laat elke schrijver zijn
  deel daar zoeken; de module van het gedeelde bestand beschrijft alleen het raamwerk.
- **Pauzeren kan niet.** Stoppen wel; een gestopte schrijver begint opnieuw met lezen.

## Wat de controle wel en niet zegt

De controle is tellen en zoeken. Hij zegt dat een vindplaats bestaat, niet dat de bewering erbij klopt. Bij het portaal bleek van
drie beschrijvingen die later opnieuw werden gelezen er één fout (verwisselde regelnummers), zonder dat de controle het zag. Zeg dat
er altijd bij en vraag Losseny of een tweede lezer de modules moet nalopen.

Schrijf een migratie of een ander bestand waarvan de naam twee keer voorkomt altijd met de map ervoor. Verwijs naar een bestand van de
documentatie zelf met een link, niet als vindplaats.

## Vastleggen

Werk in een eigen worktree en leg elke afgeronde stap vast. Samenvoegen in `main` na het woord van Losseny; daarna de worktree en
de branch opruimen. Houd het hoofdbestand bij: de stand bovenaan, elk besluit met datum, wie en het citaat, en het logboek.
