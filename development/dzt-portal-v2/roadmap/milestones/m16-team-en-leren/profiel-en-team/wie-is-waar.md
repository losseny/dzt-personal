# Feature: Wie is er op kantoor en wie is waar

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [Profiel en team](../../../../v1/modules/schil-en-home/profiel-en-team/profiel-en-team.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een medewerker ziet wie er op kantoor is volgens de agenda en zet zijn eigen stand voor vandaag. Het board toont wie er is; Wie is waar toont een kaart per collega. Een bron meldt of iemand op kantoor of via VPN is; de beheerder beheert de bronnen en de kantoorwifi per collega met een script.

## Vervangt uit v1

- PRF-19 - Wie is er op kantoor: de stand uit de agenda
- PRF-20 - De eigen stand voor vandaag zetten
- PRF-21 - Het board: wie is er
- PRF-22 - Wie is waar: een kaart per collega
- PRF-23 - Het sein van een bron: op kantoor of via VPN
- PRF-24 - Bronnen en de kantoorwifi per collega beheren (script)

## Stand in v1

Alles staat aan; kantoor per persoon staat achter `wieiswaar.wifi:<id>`. Het beheer van bronnen en kantoorwifi is een script.

## Wat anders moet dan in v1

- De afbakening besloot: Profiel en team gaat mee zoals het is.
- knelpunt 4: Aanwezigheid staat op vier schermen met drie soorten uitkomst
- knelpunt 6: Namen en vaste gegevens in de code
- knelpunt 7: Herkennen aan tekst
- knelpunt 12: Geen audit op een deel van de wijzigingen
- knelpunt 14: Staat in het geheugen van het proces
- knelpunt 15: Een sein blijft de hele dag gelden
- knelpunt 18: Het menu en de toegang lopen niet gelijk
- knelpunt 23: De werktijden zijn vast

## Hangt af van

Uren met de agenda (Milestone 3), Identiteit (Milestone 1).

## Open vragen

Geen.
