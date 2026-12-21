# Feature: De assistent-API met sessies, voorstellen en de briefing

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 8); [assistent](../../../assistent.md)

## Wat de gebruiker kan

Een app van DZT opent een sessie bij de assistent, stuurt berichten en bevestigt of annuleert een voorstel. De app leest ook de briefing en de agenda van vandaag. In v1 alleen voor de eigenaar en wie via Access en de allowlist binnenkomt.

## Vervangt uit v1

- ASS-01 - De gezondheid van de assistent-API
- ASS-02 - Toegang tot de assistent-API: Access, allowlist en herkomst
- ASS-03 - Een sessie openen en sluiten
- ASS-04 - Een bericht sturen en een demo-antwoord krijgen
- ASS-05 - Een voorstel bevestigen of annuleren
- ASS-06 - De briefing lezen
- ASS-07 - De agenda van vandaag lezen

## Stand in v1

De API staat aan, maar sessies en voorstellen geven alleen demo-antwoorden en er gaat niets naar buiten. De briefing leest echte gegevens; de agenda alleen voor de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- knelpunt 3: Veel staat alleen in het geheugen van het proces
- knelpunt 4: De assistent-API antwoordt alleen met demo-fixtures
- knelpunt 14: De agenda in de briefing volgt een andere privégrens dan Chief

## Hangt af van

De identiteit (Access) en de geheimen; de briefing leest Open en de todo's (vandaag-en-dag), de ketens (regels-en-ketens), offertes, opvolgen en de taken uit het Kantoor (kantoor-motor).

## Open vragen

Wordt de app van DZT OS in v2 een klant van de koppeling voor agents of blijft het een eigen API? Nog niet besloten.
