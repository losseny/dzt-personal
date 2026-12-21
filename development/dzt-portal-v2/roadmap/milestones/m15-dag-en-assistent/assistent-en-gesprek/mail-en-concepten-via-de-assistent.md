# Feature: Mail en concepten via de assistent

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [assistent](../../../assistent.md)

## Wat de gebruiker kan

Via de koppeling zoekt en leest een agent mail, hangt een mailgesprek aan een project, leest concepten, zet een antwoordconcept in Gmail, past een concept of voorstel aan en geeft de stand van een klant, offerte of gesprek. Alleen voor wie die rechten in het portaal heeft.

## Vervangt uit v1

- ASS-25 - Concepten lezen
- ASS-26 - Een antwoordconcept in Gmail zetten (concept_maken)
- ASS-27 - Een concept of voorstel aanpassen
- ASS-33 - Mail zoeken, lezen en aan een project hangen
- ASS-34 - De status van een klant, offerte of gesprek via Claude (project_status)

## Stand in v1

Aan; het rapport bij een concept alleen lokaal.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- knelpunt 2: Weghalen zonder de woorden waar de guard op let
- knelpunt 6: De privé-toets is samengesteld uit drie andere modules

## Hangt af van

De koppeling voor agents (deze milestone); DZT Mail (mail-kern, mail-weging-en-concepten, mail-naar-werk).

## Open vragen

Geen.
