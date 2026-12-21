# Feature: Tickets maken en afhandelen

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team maakt een ticket of krijgt er een uit een andere bron, past het aan, zet de volgende stap, de opvolgdatum en de beoogde oplossing en pakt het op. Bij een ticket schrijft het team een interne opmerking of een bericht aan de klant, met een foto, legt klantcontact vast en schrijft uren met de timer. Sluiten en heropenen, bulkacties en labels horen erbij; een mail aan de klant bereidt de collega voor met de eigen Claude.

## Vervangt uit v1

- SVC-09 - Een nieuw ticket maken
- SVC-10 - Tickets uit andere bronnen (`maakTicket`)
- SVC-11 - Een ticket aanpassen
- SVC-12 - Volgende stap, opvolgdatum en beoogde oplossing
- SVC-13 - Ik pak hem op
- SVC-14 - Sluiten en heropenen
- SVC-15 - Interne opmerking en bericht aan de klant
- SVC-16 - Foto bij een opmerking
- SVC-17 - Klantcontact vastleggen
- SVC-18 - Uren en timer op een ticket
- SVC-19 - Bulkacties
- SVC-20 - Labels beheren
- SVC-21 - Mail met mijn Claude

## Stand in v1

Achter `werk`; schrijven ook achter `werk.schrijver`, die uit begint. Mail met mijn Claude staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- knelpunt 8: Schrijven buiten `wijzig()`
- knelpunt 9: De sluitregel keurt één regel
- knelpunt 10: De foutmelding van een stagiair
- knelpunt 15: Hetzelfde op meer plekken

## Hangt af van

Tickets vinden en lezen (deze module), Uren (milestone 3) voor de timer, Mijn DZT (milestone 10) voor een bericht aan de klant en de koppeling voor agents (milestone 6) voor Mail met mijn Claude.

## Open vragen

Geen.
