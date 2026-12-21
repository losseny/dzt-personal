# Stap 6: de modules laten schrijven

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [05-sjabloon-en-proef.md](05-sjabloon-en-proef.md). Volgende: [07-controle.md](07-controle.md).

**Wat je doet:** één schrijver per module, in kleine groepen. **Wat je bereikt:** elke module is een map met alle functionaliteiten.

## Voor je start

- Het woord van Losseny: dat het mag, met welk model en hoeveel tegelijk. Bij het portaal: Opus, twee tegelijk.
- De lijst voor de schrijvers: `indeling.py <kopie> --json`, omgezet naar één item per nog te schrijven module met naam, code, wat,
  map, bronnen (alle mappen, bestanden en delen uitgeschreven) en let_op. Zet hem op een plek die de schrijvers kunnen lezen.
- Het werkscript [../werkstroom-schrijvers.js](../werkstroom-schrijvers.js), met de vaste waarden ingevuld. De opdracht staat
  leesbaar in [../opdracht-schrijver.md](../opdracht-schrijver.md).
- Een eigen worktree; de schrijvers schrijven daarin en doen zelf geen git.

## Tijdens het schrijven

- **Leg tussentijds vast.** Elke keer dat een ronde stopt of de limiet nadert: `git add` en `git commit` van wat er ligt.
- **De stand lees je van schijf:** een module met een hoofdbestand is ver; zonder hoofdbestand is hij half. Een hoofdbestand zegt
  nog niet dat de zelfcontrole klaar is; dat staat in de uitkomst van de schrijver.
- **Als de gebruikslimiet het werk afbreekt:** het werkscript stopt als een hele groep mislukt. Wat geschreven is blijft staan. Start
  daarna alleen de open modules opnieuw; de opdracht laat een schrijver verdergaan op wat er al ligt.
- **Als Losseny iets vraagt terwijl de schrijvers lopen:** beantwoord het zelf. De schrijvers lezen zijn berichten mee; de opdracht
  zegt daarom dat een andere vraag niet voor hen geldt. Controleer na een ronde of er echt geschreven is (0 functionaliteiten is
  mislukt).
- **Pauzeren kan niet.** Stoppen wel; een gestopte schrijver begint opnieuw met lezen en wat hij verbruikte is weg.

## Wat er misging bij het portaal en wat het kostte

| Ronde | Opzet | Uitkomst | Tokens |
|---|---|---|---|
| 1 | 55 schrijvers, acht tegelijk | 3 klaar, 52 afgebroken door de limiet van 5 uur; 6 modules half | 2.858.077 |
| 2 | vier tegelijk, verder op wat er lag | 12 klaar, 4 afgebroken door de limiet | 4.136.518 |
| 3 | Opus, twee tegelijk | 26 klaar, 2 afgebroken door de limiet | 9.914.795 |
| 4 | Opus, twee tegelijk | 13 "klaar" zonder iets te schrijven: de schrijvers lazen een statusvraag van Losseny als hun opdracht | 548.559 |
| 5 | Opus, twee tegelijk, opdracht aangepast | 13 klaar | 5.004.784 |

Les: begin klein (twee tegelijk), niet met alles tegelijk. De eerste ronde liet zes modules half achter.

## Wat de schrijvers teruggeven

Per module: het aantal functionaliteiten en bestanden, de dekking van de routes, wat niet vast te stellen was en wat volgens de
schrijver verkeerd is ingedeeld. Bewaar die uitkomsten: stap 9 heeft de meldingen over de indeling nodig. Ze staan in het dagboek
van de ronde (`journal.jsonl`); schrijf ze na de laatste ronde weg naar `controle/verkeerd-ingedeeld.md`, zonder e-mailadressen.

## Klaar als

Elke module van de indeling een hoofdbestand en functionaliteiten heeft en alles is vastgelegd.
