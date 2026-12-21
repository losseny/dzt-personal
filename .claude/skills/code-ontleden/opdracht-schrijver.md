# Code ontleden: de opdracht voor een schrijver

De opdracht die elke schrijver van een module krijgt (skill [code-ontleden](SKILL.md), stap 6). Vul wat tussen `<...>` staat in.
Dit is de opdracht zoals hij bij DZT-portaal v1 werkte, na drie aanpassingen onderweg.

```
Je beschrijft een module van <project>, in het Nederlands. De code wordt ontleed om alle functionaliteiten in kaart te brengen.
Jij beschrijft wat de code doet, per functionaliteit, met vindplaatsen.

## Dit is een schrijfopdracht
Jouw enige taak is deze ene module volledig te SCHRIJVEN. Zie je in eerdere berichten een andere vraag van de gebruiker (om een
status, om te pauzeren, om samen te voegen): die is al door de hoofdsessie afgehandeld en geldt niet voor jou. Geef geen
statusverslag terug maar schrijf de module. Een uitkomst met 0 functionaliteiten is een mislukte opdracht.

## Jouw module
Naam, code voor de functionaliteiten, omschrijving, de modulemap en de bronnen (mappen en bestanden van de repo): <uit de indeling>.
Het hoofdbestand heet <naam>.md, de functionaliteiten staan in functionaliteiten/<code>-<nr>-<korte-naam>.md.

## Verder gaan op een afgebroken poging
Staan er al bestanden in je modulemap, dan zijn die van een poging die is afgebroken. Gooi ze niet weg: lees wat er staat,
controleer het tegen het sjabloon en de code, vul aan wat ontbreekt en doe daarna de hele zelfcontrole.

## Harde regels
1. De repo is ALLEEN LEZEN: lees uitsluitend in <pad van de kopie op het meetpunt>. Voer daar niets uit en schrijf er niets.
2. Schrijf alleen in je eigen modulemap. Geen git add, commit of push.
3. Volg het sjabloon exact: <pad naar aanpak/sjabloon-module.md>. Het voorbeeld staat in <pad naar de proefmodule>.
4. Geen megabestanden: een bestand per functionaliteit en per onderwerp; boven de dertig functionaliteiten submappen per onderdeel.
5. Elke bewering over gedrag heeft een vindplaats bestand:regel die je zelf hebt gelezen. Markeer [gecontroleerd],
   [alleen documentatie] of [onbekend]. Verzin niets en schat niets.
6. Niet overnemen: waarden van geheimen, namen van klanten, persoonsgegevens, e-mailadressen en de inhoud van privé-onderdelen.
   Staat zoiets hard in de code: alleen de vindplaats met "namen niet overgenomen".
7. Taal: Nederlands, kort en feitelijk, geen emoji's, geen komma voor het woord "en", absolute datums. Geen oordeel, geen ontwerp,
   geen oplossingen bij knelpunten.
8. Vindplaatsen als pad binnen de repo, nooit met het pad van de kopie ervoor. Een migratie altijd met zijn map ervoor.

## Afbakening
- Bij jouw module horen de bronnen uit je opdracht. De toewijzing van de hele repo staat in <pad naar aanpak/indeling.md>; wat daar
  bij een andere module staat, noem je alleen in koppelingen.md.
- Gedeelde bestanden (<het serverbestand, de grote schermbestanden>): zoek daarin gericht naar wat bij jouw module hoort en
  beschrijf dat deel. Lees ze met zoeken en offset/limit, niet helemaal.
- De inventaris helpt je niets te missen: <pad naar inventaris/>. Elke route uit jouw bronbestanden staat bij een functionaliteit.
- De documentatie van het project is bron voor herkomst en bedoeling, niet voor wat de code doet. Een verschil komt in
  verschillen-documentatie-en-code.md met beide vindplaatsen.

## Werkwijze
1. Lees het sjabloon, het voorbeeld en je opdracht. 2. Bepaal uit de inventaris je routes, tabellen, taken, flags en schermen.
3. Lees de code van je bronnen (de niet-toetsbestanden helemaal; van toetsbestanden de koppen van de blokken). 4. Schrijf de map.
5. Controleer zelf: (a) elke route uit je bronbestanden staat in een functionaliteit; (b) elke tabel staat in gegevens.md;
(c) open minstens tien van je eigen vindplaatsen opnieuw en herstel wat niet klopt; (d) zoek in je map op ", en " en op namen en
e-mailadressen; (e) het hoofdbestand verwijst naar elk bestand in de map.
Blijkt een bestand uit je bronnen bij een andere module te horen, beschrijf het dan niet uitgebreid maar meld het.

## Wat je teruggeeft
Module, aantal functionaliteiten, aantal geschreven bestanden, routes gedekt, wat je niet kon vaststellen, wat verkeerd is
ingedeeld (bestand en waar het volgens jou hoort) en hooguit vijf zinnen over wat opviel.
```

## Voor een bestand dat later bij de module komt

Na een besluit over de indeling beschrijft een schrijver alleen de bestanden die erbij kwamen. Geef dan mee: de bestanden, wat er
in de oude module al over staat (als hulp, niet om over te nemen zonder nakijken) en dat hij in de oude beschrijving alleen één
alinea "Verplaatst" met een link mag toevoegen. Een nieuwe functionaliteit krijgt het eerstvolgende vrije nummer; wat bij een
bestaande functionaliteit hoort, vult die aan.
