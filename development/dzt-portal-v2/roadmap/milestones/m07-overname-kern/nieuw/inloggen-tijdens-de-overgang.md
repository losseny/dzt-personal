# Feature: Eén keer inloggen voor v1 en v2 tijdens de overgang

> **Status:** gepland
> **Milestone:** [m07-overname-kern](../m07-overname-kern.md)
> **Module in v1:** geen, nieuw werk
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [de overgang](../../../overgang.md); [inloggen](../../../inloggen.md)
> **Geschreven door:** Claude, 21 december 2026 (voorstel)

## Wat de gebruiker kan

Iemand die in v1 is ingelogd, komt zonder opnieuw in te loggen in v2 en andersom, zolang beide naast elkaar draaien.

## Wat anders moet dan in v1

- V1 gebruikt Cloudflare Access voor medewerkers; met on-prem vervalt dat mogelijk ([de uitgangspunten](../../../uitgangspunten.md), On-prem).
- De keuze van de inlogdienst is uitgesteld tot na het voorstel over on-prem ([inloggen](../../../inloggen.md)).

## Hangt af van

Milestone 1 (inloggen en rechten) en het besluit over de inlogdienst.

## Open vragen

- Hoe werkt dit als v1 nog via Cloudflare inlogt en v2 niet?
