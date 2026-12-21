# Feature: Elke periode vanzelf een concept van het Care-rapport

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [care](../../../../v1/modules/klanten/care/care.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Elke maand of elk kwartaal komt er per contract vanzelf een concept van het Care-rapport, met gegevens uit de database en tekst van het model, klaar voor de techneut.

## Vervangt uit v1

- CAR-18 - Elke periode vanzelf een concept van het rapport
- CAR-19 - De gegevens van het rapport verzamelen
- CAR-20 - De tekst door het model

## Stand in v1

Achter de flag `care.rapport` (true); het ticket voor de techneut alleen met `werk.schrijver`. Het verzamelen heeft geen scherm.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- Het rapport voor de klant hoort in Mijn DZT (afbakening).
- `knelpunt 2: De overstapdatum staat anders in commentaar en documentatie dan in de code`
- `knelpunt 5: Herkenning aan tekst`
- `knelpunt 11: Rekenregels voor periodes staan op meer plekken`

## Hangt af van

Care-contracten; Uren en Service (de gegevens); de achtergrondtaken en het model (fundament).

## Open vragen

Geen.
