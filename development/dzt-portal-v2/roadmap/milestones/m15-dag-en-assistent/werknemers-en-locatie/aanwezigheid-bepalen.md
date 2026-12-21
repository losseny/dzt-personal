# Feature: Aanwezigheid: thuis, kantoor of weg

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Werknemers en locatie](../../../../v1/modules/command-kantoor-en-assistent/werknemers-en-locatie/werknemers-en-locatie.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Een beheerder richt een toestel in en zet de schakelaars van locatie. Het portaal ontvangt een seintje van het toestel, bepaalt of iemand thuis, op kantoor of weg is en ruimt de stand op. Andere modules lezen de stand.

## Vervangt uit v1

- WNL-13 - Een toestel inrichten en de schakelaars van locatie zetten
- WNL-14 - Het seintje ontvangen
- WNL-15 - De stand bepalen: thuis, kantoor of weg
- WNL-20 - De stand opruimen
- WNL-21 - De stand voor andere modules

## Stand in v1

Uit: ontvangen, bepalen en de stand voor andere modules staan achter `aanwezig` (uit). Inrichten met een script; opruimen als taak.

## Wat anders moet dan in v1

- De afbakening besloot: Werknemers en locatie gaat mee zoals het is (herzien op 21 december 2026); portaal ontwikkeling.
- knelpunt 1: Twee ongelijke onderdelen in één module
- knelpunt 2: Alles is van één persoon
- knelpunt 10: Een gemist seintje laat een verkeerde stand staan
- knelpunt 14: Intrekken van een toestel wist de stand van elk toestel

## Hangt af van

De identiteit (Access) en de achtergrondtaken.

## Open vragen

Wie in het team krijgt dit in v2, nu het in v1 voor één persoon is gebouwd? Nog niet besloten.
