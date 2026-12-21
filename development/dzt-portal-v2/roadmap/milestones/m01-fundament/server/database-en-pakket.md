# Feature: De databaseverbinding en het pakket

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [server](../../../../v1/modules/platform/server/server.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [techniekkeuze](../../../techniekkeuze.md)

## Wat de gebruiker kan

De server verbindt met de database via een pool, past migraties toe, kan de laatste migratie terugdraaien en een database uit fase 1 overnemen. Het pakket legt de scripts, de afhankelijkheden en de versie van Node vast.

## Vervangt uit v1

- SRV-43 - De databaseverbinding en de pool
- SRV-44 - Migraties toepassen
- SRV-45 - De laatste migratie terugdraaien
- SRV-46 - Een database uit fase 1 overnemen
- SRV-47 - Het pakket: scripts, afhankelijkheden en de Node-versie

## Stand in v1

Staat aan; migreren loopt bij elke start. Terugdraaien en overnemen bestaan als functie, zonder route.

## Wat anders moet dan in v1

- Gaat mee, maar anders: in v2 doet het raamwerk de server, de router en het uitleveren van bestanden; wat blijft zijn de regels per adres en per rol (afbakening).
- knelpunt 15: Migreren hoort bij elke start
- knelpunt 26: Windows en één machine
- knelpunt 27: De naam loopt achter

## Hangt af van

Migraties (datamodel); de toetsketen (toetsen-en-poorten).

## Open vragen

Geen.
