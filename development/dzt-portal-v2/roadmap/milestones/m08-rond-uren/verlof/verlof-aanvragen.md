# Feature: Verlof aanvragen en het eigen saldo zien

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Verlof](../../../../v1/modules/uren-en-reizen/verlof/verlof.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker ziet per jaar zijn verlofrecht, wat opgenomen, ingepland en aangevraagd is, wat er over is en zijn saldo tijd-voor-tijd. Hij vraagt vakantie, vrije uren of overwerk aan, ziet de geschiedenis van zijn aanvragen en trekt een aanvraag in zolang er niet beslist is. Iedereen in de kring met een HR-map.

## Vervangt uit v1

- VRL-02 - Mijn verlof: het jaaroverzicht
- VRL-03 - De geschiedenis van de eigen aanvragen
- VRL-04 - Vakantie aanvragen
- VRL-05 - Vrije uren aanvragen
- VRL-06 - Overwerk zien en opgeven
- VRL-07 - Een aanvraag intrekken
- VRL-12 - Het verlofrecht per jaar
- VRL-13 - Het saldo tijd-voor-tijd

## Stand in v1

Achter de flag `verlof` (true); voor het team ook achter `verlof.team` (false). De rekenregels voor het recht en het saldo staan aan.

## Wat anders moet dan in v1

- De afbakening besloot: Verlof gaat mee zoals het is. In v1 is het achter een flag gebouwd op 19 december 2026; of het aan staat is onbekend.
- knelpunt 1: Een dag is een vijfde van de werkweek
- knelpunt 2: Vrije uren van het saldo tellen als verlof in de overwerkweek
- knelpunt 3: Geen grens aan vakantie tegen het recht
- knelpunt 4: Geen controle op overlap
- knelpunt 6: De geschreven uren zijn een ruwe som
- knelpunt 7: Overwerk in een lopende week
- knelpunt 10: Overwerk ouder dan acht weken
- knelpunt 11: De eigenaar zonder HR-map
- knelpunt 12: Het scherm staat in het bestand van een andere module
- knelpunt 15: Grens van het verlofrecht verschilt tussen scherm en server

## Hangt af van

Uren (Milestone 3) voor de geschreven uren bij overwerk; HR voor de contracturen en het verlofrecht (Milestone 16).

## Open vragen

Staat verlof in v1 aan voor het team? De afbakening noemt dat onbekend.
