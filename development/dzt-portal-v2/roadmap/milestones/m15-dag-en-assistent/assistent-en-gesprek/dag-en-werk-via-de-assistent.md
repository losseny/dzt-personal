# Feature: De dag, todo's, uren en notities via de assistent

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [assistent](../../../assistent.md)

## Wat de gebruiker kan

Via de koppeling leest een agent de dag, Open en het dashboard, maakt of leest todo's en zet ze op status, schrijft uren, zoekt en schrijft notities, leest ketenstappen en de tips van de board en Learning. Daarbij horen de tools die alleen lokaal bestaan voor privé, HR en chat.

## Vervangt uit v1

- ASS-18 - Uren via de lokale koppeling
- ASS-22 - Notities zoeken en schrijven
- ASS-24 - De dag, Open en het dashboard lezen
- ASS-28 - Een todo maken of ongedaan maken
- ASS-29 - Todo's lezen en op status zetten
- ASS-32 - Ketenstappen lezen
- ASS-37 - Tips van de board en de stand van Learning lezen
- ASS-39 - De tools die alleen lokaal bestaan (privé, HR en chat)

## Stand in v1

Aan; uren, notities en de tools voor privé, HR en chat alleen lokaal. Ketenstappen lezen krijgt op afstand een 404. Tips en Learning volgen hun eigen schakelaar.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- Welke tools een rol krijgt volgt uit de rechten per rol (eis 7); privé-onderdelen blijven afgeschermd.
- knelpunt 1: Tools op afstand die altijd 404 krijgen
- knelpunt 6: De privé-toets is samengesteld uit drie andere modules

## Hangt af van

De koppeling voor agents (deze milestone); vandaag-en-dag, Uren, Notities, regels-en-ketens, kantoor-motor (tips) en Learning.

## Open vragen

Geen.
