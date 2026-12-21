# Feature: Het Care-rapport nalopen en goedkeuren

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [care](../../../../v1/modules/klanten/care/care.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Op het scherm /carerapport leest en bewerkt de vaste techneut van het contract het rapport en zet het op Gecontroleerd. De eigenaar ziet de lijst, maakt zelf een concept en keurt goed, waarna de PDF op de klantkaart en in Mijn DZT staat; hij kan een rapport heropenen. Hij zet per contract de techneut en de aanspreekvorm.

## Vervangt uit v1

- CAR-21 - De lijst van rapporten
- CAR-22 - Zelf een concept maken
- CAR-23 - Een rapport lezen en bewerken
- CAR-24 - De poort en de vorm van de inhoud
- CAR-25 - Op Gecontroleerd zetten
- CAR-26 - Goedkeuren: de PDF op de klantkaart
- CAR-27 - Een rapport heropenen
- CAR-28 - De PDF bekijken
- CAR-29 - Techneut en aanspreekvorm per contract
- CAR-30 - Het scherm /carerapport

## Stand in v1

Alles staat aan.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- Het rapport voor de klant hoort in Mijn DZT (afbakening).
- `knelpunt 4: Drie keuringen voor een techneut`
- `knelpunt 8: Het Health Check-moment past niet bij een rapport per maand`
- `knelpunt 9: Heropenen laat de PDF staan en kan een tweede document geven`
- `knelpunt 13: Twee routes zonder uitsluiting van een democlant`
- `knelpunt 15: De PDF-cache is per proces`

## Hangt af van

Het concept van het Care-rapport; Klanten (rapporten op de klantkaart); Klantportaal (Mijn DZT); Facturen (de PDF).

## Open vragen

Geen.
