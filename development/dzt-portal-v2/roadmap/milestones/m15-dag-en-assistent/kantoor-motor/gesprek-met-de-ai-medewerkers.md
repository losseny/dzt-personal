# Feature: Het gesprek met de AI-medewerkers

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-motor](../../../../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 9); [assistent](../../../assistent.md)

## Wat de gebruiker kan

De eigenaar stuurt een bericht aan een AI-medewerker of aan de groepschat, stelt een vraag over één zaak en leest het antwoord woord voor woord. Bij nieuwe mail kijkt het team mee. Zoek uit laat een medewerker iets uitzoeken. Een daglimiet met teller begrenst de aanroepen.

## Vervangt uit v1

- KTM-10 - Een bericht aan een medewerker
- KTM-11 - Groepschat: wie het betreft
- KTM-12 - Een vraag over één zaak
- KTM-13 - Antwoord woord voor woord
- KTM-14 - Eén gesprek licht lezen
- KTM-17 - Nieuwe mail en het team kijkt mee
- KTM-19 - Daglimiet en teller
- KTM-20 - Zoek uit
- KTM-49 - Een bericht van buiten in het gesprek van een medewerker

## Stand in v1

Berichten, de groepschat en Zoek uit staan achter de flag `kantoor.motor` (uit). Een vraag over een zaak staat aan; het antwoord komt alleen met de motor. Een bericht van buiten in het gesprek gaat via een script.

## Wat anders moet dan in v1

- De afbakening besloot: het Kantoor gaat mee, maar anders. De admin-agent volgt het Kantoor met Chief op (eis 9).
- Eis 10: de admin-agent leest mee in de chat.
- knelpunt 2: Staat in het geheugen van het proces
- knelpunt 7: De daglimiet telt niet alles
- knelpunt 10: Woordenlijsten als slot
- knelpunt 15: Een bericht in het gesprek buiten de route om

## Hangt af van

De motor en de meldingen (deze milestone).

## Open vragen

Drie losse agents of één agent met drie rollen: later te besluiten (assistent, open vraag 5).
