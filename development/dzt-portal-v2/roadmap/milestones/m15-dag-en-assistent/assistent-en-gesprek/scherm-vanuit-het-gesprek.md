# Feature: Een gesprek met de assistent zet iets op het scherm

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [assistent](../../../assistent.md)

## Wat de gebruiker kan

Tijdens een gesprek met Claude zet de assistent een vast bouwblok (de dag, concepten, een klant, een offerte of een mailgesprek) op het open scherm van de eigenaar. De eigenaar ziet het blok, de pil met de naam ervan en kan terug. Alleen de eigenaar.

## Vervangt uit v1

- ASS-08 - De open stroom naar Command
- ASS-09 - Een bouwblok op het scherm zetten
- ASS-10 - Het blok tonen in Command: navigeren, de pil en Terug
- ASS-11 - De blokken zonder eigen scherm
- ASS-12 - De status van een klant, offerte of mailgesprek
- ASS-23 - Command een blok laten tonen (scherm_toon)

## Stand in v1

Aan, alleen voor de eigenaar; de tool `scherm_toon` werkt lokaal en op afstand.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- Command heeft in v2 geen eigen app meer; het scherm waar een blok op komt is het algemene portaal (afbakening Command).
- knelpunt 5: De bloklijst staat op vijf plekken
- knelpunt 6: De privé-toets is samengesteld uit drie andere modules

## Hangt af van

Command (het scherm en de pil) en de koppeling voor agents (deze milestone); de blokken lezen vandaag-en-dag, mail en klanten.

## Open vragen

Geen.
