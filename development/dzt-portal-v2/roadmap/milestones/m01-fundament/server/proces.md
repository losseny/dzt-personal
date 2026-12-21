# Feature: De server starten en afsluiten

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [server](../../../../v1/modules/platform/server/server.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [techniekkeuze](../../../techniekkeuze.md)

## Wat de gebruiker kan

De server start met alle achtergrondtaken en een gezondheidscontrole en sluit netjes af. Een beheerder kan zien of de server gezond is. Als de voordeur is ingericht, luistert de server ook op een tweede adres.

## Vervangt uit v1

- SRV-01 - Het proces starten
- SRV-02 - Netjes afsluiten
- SRV-03 - De tweede luisteraar voor de voordeur
- SRV-04 - Gezondheidscontrole
- SRV-05 - Achtergrondtaken registreren
- SRV-06 - De teller per adres aansluiten

## Stand in v1

Staat aan. Of het nette afsluiten in productie loopt is onbekend; de tweede luisteraar alleen met voordeur in de configuratie.

## Wat anders moet dan in v1

- Gaat mee, maar anders: in v2 doet het raamwerk de server, de router en het uitleveren van bestanden; wat blijft zijn de regels per adres en per rol (afbakening).
- knelpunt 13: Stand in het geheugen van één proces
- knelpunt 14: De nette afsluiting loopt volgens het commentaar niet in productie
- knelpunt 15: Migreren hoort bij elke start
- knelpunt 16: Het opstartblok is niet getoetst
- knelpunt 17: De achtergrondtaken staan niet bij hun module

## Hangt af van

Terugkerende taken op de achtergrond (achtergrond-en-ai); migraties (datamodel); de eigen voordeur (uitrol-en-bewaking).

## Open vragen

Geen.
