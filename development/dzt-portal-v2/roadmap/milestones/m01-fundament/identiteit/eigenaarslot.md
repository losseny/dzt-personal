# Feature: Het tweede slot van de eigenaar

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [identiteit](../../../../v1/modules/platform/identiteit/identiteit.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Zonder ontgrendeling is het account van de eigenaar een gewone medewerker. De eigenaar ontgrendelt met een passkey, een code-app of een herstelcode en kan zelf weer vergrendelen. Na foute pogingen volgt een blokkade. Op de server is de stand te zetten en is herstel mogelijk.

## Vervangt uit v1

- IDT-28 - De poort: zonder ontgrendeling is het eigenaarsaccount een gewone medewerker
- IDT-29 - De ontgrendelpagina
- IDT-30 - De status van het slot lezen
- IDT-31 - Een code-app instellen
- IDT-32 - Een passkey toevoegen
- IDT-33 - Ontgrendelen met een passkey
- IDT-34 - Ontgrendelen met de code-app
- IDT-35 - Ontgrendelen met een herstelcode
- IDT-36 - Blokkade na foute pogingen
- IDT-37 - Vergrendel nu
- IDT-38 - Nieuwe herstelcodes maken
- IDT-39 - Een passkey weghalen
- IDT-40 - De stand zetten en herstel op de pc

## Stand in v1

Het slot begint in de schaduw. De pagina en de routes werken in elke stand; de stand en het herstel gaan alleen met een commando op de server.

## Wat anders moet dan in v1

- Gaat mee, maar anders: inloggen en rechten gelden voor alle drie de portalen, Neryx en de agents (afbakening).
- De eigenaar wordt een rol in plaats van een e-mailadres in de code (afbakening).
- knelpunt 1: De eigenaar is een e-mailadres in de code
- knelpunt 9: Het tweede slot begint in de schaduw
- knelpunt 10: De status en de lijst passkeys zijn zonder ontgrendeling te lezen
- knelpunt 11: De teller van foute pogingen loopt niet terug
- knelpunt 12: Het scherm volgt het slot nog niet
- knelpunt 13: Het slot hangt aan de code van een andere module

## Hangt af van

Rollen en rechten; inloggen en uitloggen.

## Open vragen

Hoe het slot werkt als de eigenaar een rol wordt in plaats van een e-mailadres.
