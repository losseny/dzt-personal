# Feature: De bundels en pushmeldingen van de dag

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Vandaag en dag](../../../../v1/modules/command-kantoor-en-assistent/vandaag-en-dag/vandaag-en-dag.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De eigenaar krijgt bundels in de ochtend, na de lunch en bij het afsluiten, een weekbericht op maandag, urgent tussendoor en een vertrekmelding. Een beheerder leest de stand van de meldingen met een script.

## Vervangt uit v1

- VND-50 - De bundels: ochtend, na de lunch en afsluiten
- VND-51 - Het weekbericht op maandag
- VND-52 - Urgent tussendoor
- VND-53 - De vertrekmelding
- VND-59 - De stand van de meldingen lezen met een script

## Stand in v1

De bundels, het weekbericht en urgent staan achter `cc.push.*`. De vertrekmelding staat in de schaduw. De stand lezen gaat via de opdrachtregel.

## Wat anders moet dan in v1

- De afbakening besloot: Vandaag en dag gaat mee, maar anders. In v1 is het grotendeels gebouwd rond de dag van de eigenaar.
- knelpunt 1: Alles voor één persoon
- knelpunt 16: Het meldingenscript meldt een wijziging zonder die na te kijken
- knelpunt 17: De schakelaars van deze module en van Fit in één script, buiten de app
- knelpunt 18: `stand` toont alle pushrijen van vandaag

## Hangt af van

De push van achtergrond-en-ai en de rust van werknemers-en-locatie (deze milestone).

## Open vragen

Voor wie in het team komt dit in v2, nu het in v1 alleen voor de eigenaar is? Nog niet besloten.
