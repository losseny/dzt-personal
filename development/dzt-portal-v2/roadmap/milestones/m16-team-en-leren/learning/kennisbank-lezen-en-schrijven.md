# Feature: De kennisbank lezen, zoeken, vragen en bijwerken

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [Learning](../../../../v1/modules/team-en-leren/learning/learning.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Team en leren](../../../afbakening/team-en-leren.md)

## Wat de gebruiker kan

Het team leest de kennisbank met procedures, troubleshooting en handleidingen, zoekt en filtert erin en ziet plaatjes in een artikel. Een collega maakt een nieuw artikel, bewerkt een artikel of past het aan met de AI. Met Vraag de kennisbank stelt het team een vraag; elk artikel heeft een vaste link. Claude gebruikt de kennisbank ook.

## Vervangt uit v1

- LRN-40 - De kennisbank lezen, zoeken en filteren
- LRN-41 - Plaatjes in een artikel
- LRN-42 - Nieuw artikel en Bewerken
- LRN-43 - Aanpassen met de AI
- LRN-44 - Vraag de kennisbank
- LRN-51 - De vaste link van een kennisartikel

## Stand in v1

Achter de flag `learning.kennis` (true). De vaste link werkt op elk adres.

## Wat anders moet dan in v1

- De afbakening besloot: Learning gaat mee zoals het is; de kennisbank wordt ook door het team en door Claude gebruikt.
- knelpunt 7: De kennisbank in één antwoord
- knelpunt 8: Daglimieten tellen in de audit
- knelpunt 9: Laatste schrijver wint bij Bewerken
- knelpunt 12: Learning leest uit Privé
- knelpunt 13: De lijst van soorten staat op drie plekken

## Hangt af van

Het model voor tekst; Service (Milestone 4) en Zoeken gebruiken de kennisbank; de team-MCP met de tools `kennis_*`.

## Open vragen

Geen.
