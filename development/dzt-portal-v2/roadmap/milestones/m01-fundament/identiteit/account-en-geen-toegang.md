# Feature: Van identiteit naar account

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [identiteit](../../../../v1/modules/platform/identiteit/identiteit.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [eisen](../../../eisen.md)

## Wat de gebruiker kan

Na het inloggen hoort bij een identiteit een account met een rol. Een teamlid ziet wie hij is en wat hij mag. Wie geen actief account heeft, ziet Geen toegang en de kopieën op het toestel worden gewist.

## Vervangt uit v1

- IDT-10 - Van identiteit naar account
- IDT-11 - Wie ben ik
- IDT-12 - Geen actief account: Geen toegang en opruimen op het toestel

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: inloggen en rechten gelden voor alle drie de portalen, Neryx en de agents (afbakening).
- knelpunt 19: Een toestel dat de server niet bereikt wordt niet opgeruimd
- knelpunt 20: Elke nieuwe opslagplek op het toestel moet ook in `opslot.js`

## Hangt af van

Inloggen en uitloggen; rollen en rechten.

## Open vragen

Geen.
