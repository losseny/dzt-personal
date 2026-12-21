# Feature: Content Hub: video's aanleveren

> **Status:** gepland
> **Milestone:** [m17-marketing-en-eigenaar.md](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [marketing-en-content.md](../../../../v1/modules/marketing/marketing-en-content/marketing-en-content.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening marketing](../../../afbakening/marketing.md); [eisen.md](../../../eisen.md), eis 1 en eis 2

## Wat de gebruiker kan

De eigenaar opent de Content Hub, ziet de lijst van zijn video's en uploadt een praatvideo in delen. Vanaf de telefoon kan hij een video direct naar de Content Hub delen. Alleen de eigenaar komt in de Content Hub en alleen bij zijn eigen video's.

## Vervangt uit v1

- MKT-20 - Toegang tot de Content Hub
- MKT-21 - De lijst van video's
- MKT-22 - Een video uploaden in delen
- MKT-23 - Delen vanaf de telefoon

## Stand in v1

Aan: de flag `content` staat aan. Het agent-account komt er niet in.

## Wat anders moet dan in v1

- Afbakening: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 13: Een afgebroken upload blijft staan.
- knelpunt 15: Een gedeelde video kan verloren gaan.
- knelpunt 19: De Content Hub leunt op de servicewerker van Command.

## Hangt af van

Het herkennen van de eigenaar; de servicewerker van het portaal voor delen vanaf de telefoon.

## Open vragen

Geen
