# Feature: Vraag DZT: een vraag stellen aan het portaal

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 8)

## Wat de gebruiker kan

Een collega stelt een vraag in het zoekvenster of op het ticketscherm. Het antwoord komt eerst uit regels en de eigen index; op een tik gaat de vraag naar de assistent. De collega geeft een duim, loopt een beslisboom af en ziet bij een ticket wat we al weten. Wie Vraag DZT ziet, staat in een schakelaar.

## Vervangt uit v1

- ASS-40 - Wie Vraag DZT ziet: de schakelaar vraagdzt
- ASS-41 - Een vraag stellen: sleutels, regels en de eigen index
- ASS-42 - De vraag aan de assistent op een tik
- ASS-43 - Een duim op een antwoord
- ASS-47 - Een beslisboom openen en aflopen
- ASS-48 - Wat we al weten bij een ticket
- ASS-49 - Vraag DZT van oktober zetten en de laatste vragen lijsten (beheerscript `scripts/vraag.mjs`)
- ASS-50 - Vraag DZT voor het team (versie van oktober)

## Stand in v1

De nieuwe Vraag DZT staat achter de instelling `vraagdzt` (beginwaarde: alleen de eigenaar). De oudere versie van oktober staat uit sinds migratie 1344; het beheerscript kan haar weer aanzetten.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder. De afbakening noemt de twee versies van Vraag DZT naast elkaar.
- knelpunt 8: Het id van de AI-vraag wordt geraden als de laatste
- knelpunt 10: Twee versies van Vraag DZT
- knelpunt 15: Het beheerscript laat geen spoor na

## Hangt af van

Zoeken en inbox (de eigen index), Learning (de kennisvraag en de beslisbomen), het privacyfilter van achtergrond-en-ai en het ticketscherm van Werk.

## Open vragen

Geen.
