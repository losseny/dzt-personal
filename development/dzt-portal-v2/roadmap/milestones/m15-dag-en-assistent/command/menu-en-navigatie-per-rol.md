# Feature: Menu, navigatie en beginscherm per rol

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Command](../../../../v1/modules/command-kantoor-en-assistent/command/command.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een gebruiker ziet het menu van de eigen rol met tellers van wat openstaat. De gebruiker begint op het beginscherm van die rol. De gebruiker gaat naar een scherm op het adres of via Alles, waar elk scherm op één plek staat. Het portaal is op het beginscherm van het toestel te zetten.

## Vervangt uit v1

- CMD-01 - De pagina van Command
- CMD-02 - Het menu per rol
- CMD-03 - Tellers van wat openstaat
- CMD-04 - Navigeren op het adres
- CMD-05 - Het beginscherm per rol
- CMD-06 - Alles: elk scherm op één plek
- CMD-46 - Command op het beginscherm van het toestel

## Stand in v1

Aan. Op het portaal is het menu ingekort en wordt Alles doorgestuurd.

## Wat anders moet dan in v1

- De afbakening besloot: Command wordt samengevoegd. In v2 is er geen eigen app: de schermen gaan op in het algemene portaal, achter rechten.
- De schermen die alleen van de eigenaar zijn komen in het algemene portaal, afgeschermd met inloggen en rechten; de eigenaar wordt een rol (drie portalen).
- knelpunt 1: Eén bestand voor bijna alle schermen
- knelpunt 2: De eigenaar herkend aan een vast e-mailadres
- knelpunt 3: Twee toetsen voor "eigenaar"
- knelpunt 5: Drie lijsten van schermen
- knelpunt 15: Het manifest start op `/`, ook voor Command op het portaal

## Hangt af van

De schil van het portaal (het menu) en de identiteit (`/api/ik` en de rollen).

## Open vragen

Geen.
