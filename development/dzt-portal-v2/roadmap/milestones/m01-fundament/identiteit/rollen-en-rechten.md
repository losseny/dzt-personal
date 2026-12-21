# Feature: Rollen en rechten

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [identiteit](../../../../v1/modules/platform/identiteit/identiteit.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [eisen](../../../eisen.md), [assistent](../../../assistent.md)

## Wat de gebruiker kan

Elke rol heeft een vaste set rechten. Per persoon kan een module uit. Het account van de eigenaar, het agent-account en de hoge rollen zijn beschermd. Geldrechten liggen alleen bij de eigenaar.

## Vervangt uit v1

- IDT-15 - Rechten per rol
- IDT-16 - Toegang per persoon: een module uit
- IDT-17 - Geldrechten alleen bij het account van de eigenaar
- IDT-22 - Bescherming van het eigenaarsaccount, het agent-account en de hoge rollen

## Stand in v1

Staat aan; geldrechten hangen in v1 aan het account van de eigenaar.

## Wat anders moet dan in v1

- Gaat mee, maar anders: inloggen en rechten gelden voor alle drie de portalen, Neryx en de agents (afbakening).
- De eigenaar wordt een rol in plaats van een e-mailadres in de code (afbakening).
- Eis 7: de koppeling voor agents met rechten per rol bewaakt ook de grens tussen admin, team en klant (eisen.md).
- knelpunt 1: De eigenaar is een e-mailadres in de code
- knelpunt 5: Rollen zonder rechten
- knelpunt 6: Rechten in productie kunnen afwijken van de migraties
- knelpunt 7: Namen in de code en in migraties
- knelpunt 8: De rollenlijst staat op meer plekken

## Hangt af van

De gegevens van het platform (identiteit, rollen en rechten).

## Open vragen

Geen.
