# Feature: Storingen uit de monitoring

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md); [eisen, eis 5](../../../eisen.md)

## Wat de gebruiker kan

Een monitoringmail wordt per apparaat vastgelegd en aan klant, project en documentatie gekoppeld. Duurt een storing 30 minuten, dan komt er een ticket; is het stil, dan gaat het dicht. Het team bekijkt de storingen, stuurt ze door of maakt er zelf een ticket van.

## Vervangt uit v1

- SVC-35 - Monitoringmail vastleggen per apparaat
- SVC-36 - Apparaat koppelen aan klant, project en documentatie
- SVC-37 - Ticket na 30 minuten
- SVC-38 - Stil is dicht
- SVC-39 - Storingen bekijken en doorsturen
- SVC-40 - Maak ticket bij een storing

## Stand in v1

Achter de flags `werk.storing`, `werk.storing.ticket` en `werk.storing.sluiten` (beginwaarde aan); ticket en sluiten draaien pas als het portaal schrijft.

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- knelpunt 3: Weer online bestaat niet
- knelpunt 4: Klant en apparaat op woorden
- knelpunt 8: Schrijven buiten `wijzig()`

## Hangt af van

Tickets maken en afhandelen (deze module) en de documentatie van de apparaten (Project-documenten, milestone 9). Meldingen van Neryx komen binnen volgens eis 5.

## Open vragen

Geen.
