# Feature: Het bord Werknemers: de AI-sessies van vandaag

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Werknemers en locatie](../../../../v1/modules/command-kantoor-en-assistent/werknemers-en-locatie/werknemers-en-locatie.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De eigenaar ziet op het bord Werknemers de sessies met hun stand, altijd met een volgende stap, de signalen Stil en Te groot en de achtergrondcollega's van vandaag. Een antwoord is te kopiëren en de sessie te openen. Bij Wacht op jou gaat het belletje.

## Vervangt uit v1

- WNL-05 - Het bord lezen
- WNL-06 - Altijd een volgende stap
- WNL-07 - Signalen Stil en Te groot
- WNL-08 - Achtergrondcollega's van vandaag
- WNL-09 - Het scherm Werknemers op het portaal
- WNL-10 - Een antwoord kopiëren en de sessie openen
- WNL-11 - Het belletje bij Wacht op jou

## Stand in v1

Aan; het belletje staat achter `werknemers.belletje` (uit).

## Wat anders moet dan in v1

- De afbakening besloot: Werknemers en locatie gaat mee zoals het is (herzien op 21 december 2026); portaal ontwikkeling.
- knelpunt 2: Alles is van één persoon
- knelpunt 4: Het bord rekent met twee dagen
- knelpunt 5: De achtergrondcollega's hangen aan de tekst van het log
- knelpunt 6: Wacht hangt aan de tekst van Claude Code
- knelpunt 7: Het bord toont hooguit 100 sessies
- knelpunt 9: Het bord en de chip kijken anders naar een lokale identiteit
- knelpunt 15: Het scherm Werknemers staat in een bestand van een andere module

## Hangt af van

Een werkplek met Claude Code koppelen (deze milestone), het belletje van de inbox en het menu van de schil.

## Open vragen

Wie in het team krijgt dit in v2, nu het in v1 voor één persoon is gebouwd? Nog niet besloten.
