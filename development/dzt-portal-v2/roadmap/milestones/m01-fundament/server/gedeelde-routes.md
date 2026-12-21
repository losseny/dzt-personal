# Feature: Gedeelde routes van het portaal

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [server](../../../../v1/modules/platform/server/server.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Elk scherm kan vragen wie de gebruiker is en wat hij mag zien, de schakelaars en de stand van de achtergrond bekijken en de lijsten voor keuzevelden ophalen. Een beheerder beheert accounts en de stamdata van klanten, projecten en taken. In v1 staan hier ook de urenroutes, de audit van een object en de CEO-route van Learning.

## Vervangt uit v1

- SRV-26 - Wie ben ik en wat mag ik zien
- SRV-27 - Schakelaars bekijken
- SRV-28 - De stand van de achtergrond bekijken
- SRV-29 - Lijsten voor de keuzevelden
- SRV-30 - De urenroutes die in server.mjs staan
- SRV-31 - De audit van één object lezen
- SRV-32 - Accounts beheren
- SRV-33 - Stamdata: klanten, projecten en taken
- SRV-34 - De CEO-route van Learning

## Stand in v1

Staat aan. De audit van een object heeft geen scherm; de CEO-route van Learning staat achter LEARNING_VLAG; het gedrag van de urenroutes staat bij module uren.

## Wat anders moet dan in v1

- Gaat mee, maar anders: in v2 doet het raamwerk de server, de router en het uitleveren van bestanden; wat blijft zijn de regels per adres en per rol (afbakening).
- knelpunt 2: Routes van andere modules staan in `server.mjs`
- knelpunt 22: `GET /api/audit` heeft geen scherm
- knelpunt 23: Een taak kan alleen worden aangemaakt
- knelpunt 24: `GET /api/lijsten` geeft alles in één keer
- knelpunt 25: `GET /api/ik` leest veel vlaggen per aanroep

## Hangt af van

Rollen en rechten en accounts beheren (identiteit); de modules uren, klanten, projecten en learning.

## Open vragen

Geen.
