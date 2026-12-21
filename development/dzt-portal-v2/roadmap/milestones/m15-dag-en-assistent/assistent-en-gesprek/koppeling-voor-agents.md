# Feature: De koppeling voor agents met een eigen account

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 7); [assistent](../../../assistent.md); [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een agent zoals Claude werkt met het portaal via een koppeling: lokaal op de werkplek of op afstand met een eigen agent-account. Het account mag alleen de routes die voor de agent openstaan. Ingericht door een beheerder.

## Vervangt uit v1

- ASS-15 - De lokale koppeling voor Claude (stdio)
- ASS-16 - De koppeling op afstand (Streamable HTTP)
- ASS-17 - Het agent-account en zijn routes

## Stand in v1

De lokale koppeling staat aan als hij bij Claude Code is aangemeld. De koppeling op afstand is gebouwd maar draait niet als dienst; het agent-account begint inactief.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- Eis 7: de koppeling heeft rechten per rol en bewaakt de grens tussen admin, team en klant.
- De koppeling voor agents en Neryx hoort bij de kern, niet bij een van de drie voorkanten (drie portalen).
- knelpunt 1: Tools op afstand die altijd 404 krijgen
- knelpunt 2: Weghalen zonder de woorden waar de guard op let
- knelpunt 7: Namen en adressen hard in de code
- knelpunt 12: Dezelfde instructie en grenzen op twee plekken
- knelpunt 13: Een bekende beperking in de padkeuring

## Hangt af van

De identiteit (Access), de geheimen en de routes van alle modules die een tool aanroept.

## Open vragen

Drie losse agents of één agent met drie rollen: later te besluiten (assistent, open vraag 5). Wat de assistent zelf mag en waarvoor een Ja nodig is: later te bepalen (assistent, open vraag 3).
