# Feature: Gedeelde hulpfuncties voor de modules

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [server](../../../../v1/modules/platform/server/server.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Alle modules gebruiken dezelfde bouwstenen: CSV voor Excel, keuringen met een foutcode, audit schrijven en een vlag lezen, de eigen kring, modules die per persoon uit kunnen, een klantnaam in een tekst vinden, de keuring voor een correctie op een rit of bon en een vrije poort zoeken.

## Vervangt uit v1

- SRV-35 - CSV voor Excel maken
- SRV-36 - Gedeelde keuringen en de fout met een code
- SRV-37 - Audit schrijven en een vlag lezen
- SRV-38 - De eigen kring
- SRV-39 - Modules die per persoon uit kunnen
- SRV-40 - Een klantnaam in een tekst vinden
- SRV-41 - De keuring voor een correctie op een rit of bon
- SRV-42 - Een vrije poort zoeken

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: in v2 doet het raamwerk de server, de router en het uitleveren van bestanden; wat blijft zijn de regels per adres en per rol (afbakening).

## Hangt af van

De gegevens van het platform (audit en vlaggen, datamodel).

## Open vragen

Geen.
