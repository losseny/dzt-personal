# Feature: De wachter: bewaken en herstellen

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [uitrol-en-bewaking](../../../../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

De wachter controleert de gezondheid van het portaal, herstelt de server of de tunnel als die niet antwoordt en meet antwoordtijd, geheugen en processor. Bij weinig geheugen sluit hij programma's. De beheerder krijgt mail bij een probleem, bij herstel en bij signalen zoals een te oude back-up of een volle schijf. Er is ook een controle van buitenaf.

## Vervangt uit v1

- UIT-22 - De gezondheidsroute
- UIT-23 - De server herstellen als hij niet antwoordt
- UIT-24 - De tunnel herstarten als het portaal van buitenaf weg is
- UIT-25 - Meten: antwoordtijd, geheugen en processor
- UIT-26 - Programma's sluiten bij weinig geheugen
- UIT-27 - Mail bij een probleem, bij herstel en na de nacht
- UIT-28 - Mail bij een structureel probleem
- UIT-29 - Bewaking van de AI-login
- UIT-30 - Signalen: back-up te oud, schijf bijna vol, tunnel dubbel
- UIT-31 - Schakelaars, stand, pauze, proefmail en droog
- UIT-32 - Externe controle vanaf GitHub

## Stand in v1

Staat aan als de wachtertaak is geregistreerd. Sluiten en mailen kunnen met een bestand uit. Of de controle van buitenaf draait is onbekend.

## Wat anders moet dan in v1

- Gaat mee, maar anders: starten, uitrollen, back-up en bewaking worden opnieuw ingericht voor de nieuwe techniek en voor on-prem (afbakening).
- knelpunt 9: Alles hangt aan Windows
- knelpunt 10: De wachter en zijn toets
- knelpunt 11: De wachter meet het klantportaal, niet het portaal
- knelpunt 12: Opruimen in de wachter hangt aan de mailteller
- knelpunt 13: De mail van de wachter heeft dezelfde afhankelijkheden als wat hij bewaakt
- knelpunt 14: De wachter sluit programma's geforceerd
- knelpunt 15: Een droge ronde schrijft toch een meting

## Hangt af van

De server als dienst starten en herstarten; de mailrelay; back-up en herstel.

## Open vragen

Geen.
