# Feature: Een werkplek met Claude Code koppelen

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Werknemers en locatie](../../../../v1/modules/command-kantoor-en-assistent/werknemers-en-locatie/werknemers-en-locatie.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Een beheerder richt een werkplek in met een sleutel en schakelaars. De hook van Claude Code op die werkplek stuurt een sein; het portaal ontvangt het, volgt de stand van elke sessie en ruimt sessies na 30 dagen op.

## Vervangt uit v1

- WNL-01 - Een werkplek inrichten: sleutel en schakelaars
- WNL-02 - De hook van Claude Code stuurt een sein
- WNL-03 - Het portaal ontvangt een sein
- WNL-04 - De stand van een sessie volgen
- WNL-12 - Sessies opruimen na 30 dagen

## Stand in v1

Aan waar de hook staat; de installatie op de werkplekken is onbekend. Ontvangen staat achter `werknemers` (aan). Inrichten met een script op de server.

## Wat anders moet dan in v1

- De afbakening besloot: Werknemers en locatie gaat mee zoals het is (herzien op 21 december 2026); portaal ontwikkeling.
- knelpunt 1: Twee ongelijke onderdelen in één module
- knelpunt 2: Alles is van één persoon
- knelpunt 3: De remmen staan in het geheugen
- knelpunt 6: Wacht hangt aan de tekst van Claude Code
- knelpunt 8: Ingetrokken werkplek, sessies blijven

## Hangt af van

De identiteit en de sleutels (Access) en de achtergrondtaken (opruimen).

## Open vragen

Wie in het team krijgt dit in v2, nu het in v1 voor één persoon is gebouwd? Nog niet besloten.
