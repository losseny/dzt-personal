# Feature: Project en tickets in Mijn DZT

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant ziet de stand van zijn project, wat hij moet doen en wat er deze week gebeurt. Hij opent een actie of ticket, reageert erop en maakt zelf een ticket van een vraag of wijzigingsverzoek.

## Vervangt uit v1

- KPO-05 - Overview: de stand, wat de klant moet doen en deze week
- KPO-06 - Project: acties met houder en de voortgang
- KPO-07 - Een actie openen en een comment plaatsen
- KPO-08 - Tickets: de lijst met de stand in de taal van de klant
- KPO-09 - Een ticket openen en antwoorden
- KPO-10 - Create a ticket: een vraag of wijzigingsverzoek wordt een ticket

## Stand in v1

Achter de flag `klantportaal` (false).

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 9: Plafonds geteld in de audit`
- `knelpunt 14: Namen en adressen hard in de code`
- `knelpunt 15: Wie een melding krijgt, staat deels in een trigger`

## Hangt af van

Mijn DZT openen; Service en Projecten (tickets, acties en voortgang).

## Open vragen

Geen.
