# Feature: Werk als app installeren en delen naar DZT

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Werk-scherm](../../../../v1/modules/werk/werk-scherm/werk-scherm.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Werk is als app op het beginscherm te zetten. Op Android stuurt de eigenaar vanuit het deelmenu een bericht naar DZT; het komt in Gedeeld uit WhatsApp, met een voorstel voor een ticket dat pas op Maak ticket een ticket wordt.

## Vervangt uit v1

- WSC-10 - Delen naar DZT vanaf Android
- WSC-14 - Installeren op het beginscherm
- WSC-26 - Gedeeld uit WhatsApp

## Stand in v1

Aan. Delen naar DZT en Gedeeld zijn alleen voor de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: Werk-scherm wordt samengevoegd. In v2 is het geen eigen module; de schermen horen bij Service en Projecten.
- Gedeeld uit WhatsApp is in v1 een eigen module (milestone 13); dit scherm hoort daarbij.
- knelpunt 11: De naam van de app verschilt per plek
- knelpunt 13: Het manifest staat bij een andere module dan de schil

## Hangt af van

De schil van Werk (deze module) en Gedeeld uit WhatsApp (milestone 13).

## Open vragen

Welke rol in v2 mag delen naar DZT; in v1 alleen de eigenaar.
