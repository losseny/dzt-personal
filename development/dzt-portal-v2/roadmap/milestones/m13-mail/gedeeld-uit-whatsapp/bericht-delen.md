# Feature: Een bericht uit WhatsApp naar het portaal delen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Gedeeld uit WhatsApp](../../../../v1/modules/mail-en-communicatie/gedeeld-uit-whatsapp/gedeeld-uit-whatsapp.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

De eigenaar deelt een bericht, bijvoorbeeld uit WhatsApp, naar het portaal: vanaf de iPhone met een opdracht die een eigen toestelsleutel gebruikt, of vanaf Android via het deelmenu van de Werk-app. Zonder verbinding wacht het bericht in de wachtrij van Werk. Een beheerder maakt toestelsleutels, trekt ze in en ziet hun stand.

## Vervangt uit v1

- DEL-01 - Een bericht delen vanaf de iPhone (opdracht Naar DZT)
- DEL-02 - Een bericht delen vanaf Android via de Werk-app
- DEL-03 - Delen zonder verbinding: de wachtrij van Werk
- DEL-11 - Toestelsleutels maken, intrekken en de stand tonen

## Stand in v1

Alles staat aan; de toestelsleutels beheert een script op de server.

## Wat anders moet dan in v1

- De afbakening besloot op 21 december 2026: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 4: De rem staat in het geheugen
- knelpunt 5: Twee ingangen met verschillende regels
- knelpunt 12: Bereikbaarheid per host

## Hangt af van

De Werk-app (het deelmenu en de wachtrij, module werk-scherm); de achtergrondtaken.

## Open vragen

De module is in v1 voor één persoon gebouwd. Of het team er in v2 ook mee deelt, is niet besloten.
