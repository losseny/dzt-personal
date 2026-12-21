# Feature: De bedrijfsgegevens uit het archief halen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bedrijf](../../../../v1/modules/geld/bedrijf/bedrijf.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Wie op de pc werkt draait een import die de bedrijfsgegevens uit het Notion-archief haalt: registratie, vorig adres en contactpersoon, de contracttabel, leveranciers en adviseurs, website, trainingspartner en reiskostenregeling. Wat nog niet is vastgelegd staat apart in het overzicht.

## Vervangt uit v1

- BDR-04 - De import uit het Notion-archief draaien
- BDR-05 - Registratie, vorig adres en contactpersoon uit het bedrijfsprofiel
- BDR-06 - De contracttabel uit het bedrijfsprofiel
- BDR-07 - Leveranciers en adviseurs uit het archief
- BDR-08 - Website, trainingspartner en reiskostenregeling
- BDR-09 - Wat nog niet is vastgelegd

## Stand in v1

Aan; de import is een opdracht op de opdrachtregel.

## Wat anders moet dan in v1

- De afbakening besloot: Bedrijf gaat mee zoals het is, in het algemene portaal. Het bedrijfsoverzicht is alleen voor de eigenaar.
- knelpunt 1: De opdrachtregel van de import herkent zichzelf misschien niet
- knelpunt 2: Een gedeeltelijke import vervangt een volledige
- knelpunt 3: De unieke sleutel kan de import laten mislukken
- knelpunt 4: Vaste bronnen en namen in de code
- knelpunt 5: Wat nog niet is vastgelegd, verandert niet mee
- knelpunt 6: Het uitlezen hangt aan de vorm van de tekst
- knelpunt 9: Geen spoor van de import

## Hangt af van

Het Notion-archief als bron. De module notion-archief zit niet in een milestone: de gegevens verhuizen mee, de functionaliteit niet.

## Open vragen

Blijft de import uit het archief in v2 nodig, nu notion-archief niet in een milestone zit, of verhuizen de bedrijfsgegevens alleen als gegevens mee?
