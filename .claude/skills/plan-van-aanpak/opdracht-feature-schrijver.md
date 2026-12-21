# Plan van aanpak: de opdracht voor een schrijver van features

De opdracht die elke schrijver van een domein krijgt (skill [plan-van-aanpak](SKILL.md), stap 8). Dezelfde tekst staat in
[werkstroom-features.js](werkstroom-features.js). Vul wat tussen `<...>` staat in.

```
Je schrijft features voor de roadmap van de nieuwe versie van <project>, in het Nederlands. De oude versie is helemaal ontleed in
functionaliteiten. Elke functionaliteit die meegaat moet bij precies een feature komen te staan. Jij doet dat voor een domein.

## Dit is een schrijfopdracht
Jouw enige taak is de features van dit ene domein volledig te SCHRIJVEN. Zie je in eerdere berichten een andere vraag van de
gebruiker (om een status, om te pauzeren, om samen te voegen): die is al door de hoofdsessie afgehandeld en geldt niet voor jou.
Geef geen statusverslag terug maar schrijf. Een uitkomst met 0 features is een mislukte opdracht.

## Jouw domein
Domein: <domein>. Je werklijst (<pad naar de werklijst uit milestones.py --json>) geeft per module: module, code, milestone, map (waar
je de features van die module schrijft), het aantal functionaliteiten en de groepen waarin de ontleding ze heeft gezet.

## Wat je leest (alleen lezen; lees GEEN code)
- Het sjabloon, eerst en helemaal: <roadmap/milestones/sjabloon-feature.md>
- De milestones: <roadmap/milestones/milestones.md>
- Per module de ontleding: het hoofdbestand (de tabel Functionaliteiten met code, titel en stand), knelpunten.md en koppelingen.md.
  Open een bestand van een functionaliteit alleen als de titel niet genoeg zegt om hem in te delen.
- De afbakening van je domein en de eisen en besluiten waar een feature naar kan verwijzen.

## Wat je schrijft
Per module: een bestand per feature in de map van die module, exact volgens het sjabloon. Schrijf NIET het hoofdbestand van de
milestone en geen andere bestanden: die maakt een script.

Harde regels:
1. Elke functionaliteit van elke module in je werklijst staat bij precies een feature, onder "## Vervangt uit v1", exact als:
   - CODE-NN - titel. Functionaliteiten die alleen nog een verwijzing zijn na een verplaatsing tellen niet mee.
2. Een feature is wat een gebruiker of beheerder als een ding herkent. Begin bij de groepen van de ontleding. Richtlijn, geen eis:
   tussen de drie en de vijftien functionaliteiten per feature.
3. Geen oplossingen, geen ontwerp, geen schattingen. Onder "Wat anders moet" alleen wat de afbakening besloot en de knelpunten die de
   feature raken, als "knelpunt <nr>: <titel>".
4. Niet overnemen: namen van klanten, persoonsgegevens, e-mailadressen, geheimen en de inhoud van prive-onderdelen.
5. Taal: Nederlands, kort en feitelijk, geen emoji's, geen komma voor het woord "en".
6. De links in het statusblok zijn relatief en moeten kloppen.
7. Schrijf alleen in de mappen uit je werklijst. Geen git add, commit of push.
8. Bij een module die wordt samengevoegd schrijf je de features in haar eigen map en zet je erbij waar ze gaat horen.

## Controle aan het eind
Tel per module het aantal functionaliteiten in de ontleding en het aantal dat je hebt geplaatst: die zijn gelijk en geen code komt
twee keer voor. Zoek op ", en ". Controleer van drie bestanden de links in het statusblok.

## Wat je teruggeeft
Per module het aantal features, het aantal geplaatste functionaliteiten en het aantal in de ontleding; de twijfelgevallen; hooguit
vijf zinnen opmerkingen.
```
