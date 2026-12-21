# Stap 5: het sjabloon en de proefmodule

Stap van de skill [code-ontleden](../SKILL.md). Vorige: [04-indeling.md](04-indeling.md). Volgende: [06-schrijven.md](06-schrijven.md).

**Wat je doet:** het sjabloon klaarzetten en één module laten schrijven. **Wat je bereikt:** de diepte, de opbouw en de opdracht
zijn getoetst voordat het dure werk begint.

## Het sjabloon

Kopieer [../sjabloon-module.md](../sjabloon-module.md) naar `aanpak/sjabloon-module.md` en pas aan: het meetpunt, de gedeelde
bestanden (regel 10), wat privé is (regel 6) en de velden die voor dit project niet gelden. Een module is een map: een hoofdbestand,
een bestand per functionaliteit in `functionaliteiten/` en een bestand per onderwerp.

## De proefmodule kiezen

Kies een module van gemiddelde omvang die alles raakt wat het sjabloon kan bevatten: schermen, routes, tabellen, een achtergrondtaak,
flags, rechten, toetsen en besluiten in de documentatie. Bij het portaal: Uren, de eerst gebouwde module.

## Laten schrijven

Eén schrijver (een agent), met de opdracht uit [../opdracht-schrijver.md](../opdracht-schrijver.md). Vraag in het verslag
uitdrukkelijk waar het sjabloon wrong of iets miste: dat is de belangrijkste uitkomst van de proef.

## Zelf nalopen

Voor je de proef voorlegt:

1. **Steekproef in de code:** open minstens dertien vindplaatsen uit de module zelf in de kopie en kijk of de bewering klopt. Neem
   ook de zwaarste beweringen (de verschillen met de documentatie).
2. **Volledigheid:** elke route uit de bestanden van de module staat bij een functionaliteit. Let op: bij het portaal stonden de
   kernroutes van Uren in het serverbestand en niet in de module.
3. **Taal en gegevens:** geen komma voor "en", geen emoji's, geen klantnamen, e-mailadressen of geheimen.

## Voorleggen

Leg voor: het aantal functionaliteiten, verschillen en knelpunten, wat je zelf hebt nagelopen en wat niet, wat de proef kostte in
tokens en waar het sjabloon is bijgesteld. Vraag:

1. Is de proef zoals je hem wilt (diepte, opbouw, lengte)?
2. Klopt de indeling?
3. Mag de rest met meer schrijvers tegelijk, met welk model en hoeveel tegelijk?

## Wat de proef bij het portaal leerde

- Routes en schermen staan buiten de module: een vaste zoekstap in het sjabloon (regel 10).
- Eén stuk werk heeft soms twee schermen met verschillende mogelijkheden: het veld Schermen en regel 12.
- Automaten hebben geen route en één route dient soms meer functionaliteiten: het veld "Routes, functie of taak".
- Onderdelen achter een flag, in de schaduw of op een scherm waar de gebruiker vandaan wordt gestuurd: het veld Stand in v1.
- Eén bestand van 904 regels was niet de bedoeling: een map per module met een bestand per functionaliteit.
- Een tweede proef met een ander model (Opus) op één module gaf hetzelfde niveau; daarna is de rest daarmee geschreven. Of dat
  de gebruikslimiet spaart is niet aangetoond: het aantal tokens per module was van dezelfde orde.

## Klaar als

Losseny de proef heeft goedgekeurd, het sjabloon is bijgesteld en hij heeft gezegd hoe de rest geschreven wordt.

Kosten bij het portaal: de proef met Uren 574.173 tokens (46 functionaliteiten); de proef met Opus 421.563 tokens (31).
