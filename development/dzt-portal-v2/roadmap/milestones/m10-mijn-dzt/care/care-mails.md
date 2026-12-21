# Feature: Mails aan de klant over Care

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [care](../../../../v1/modules/klanten/care/care.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

De eigenaar bekijkt en verstuurt de welkomstmail van een contract en de mail dat een rapport klaar is; die laatste kan ook vanzelf bij goedkeuren gaan.

## Vervangt uit v1

- CAR-31 - De klaar-mail versturen
- CAR-32 - Vanzelf versturen bij goedkeuren
- CAR-33 - De welkomstmail bekijken en versturen

## Stand in v1

De klaar-mail en de welkomstmail draaien in de schaduw (`care.mail` false); vanzelf versturen staat achter `care.mail.auto` (false).

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Twee welkomstmails voor hetzelfde contract`
- `knelpunt 6: Namen en gegevens hard in de code`
- knelpunt 7: Een mail kan op `bezig` blijven staan
- `knelpunt 13: Twee routes zonder uitsluiting van een democlant`

## Hangt af van

Het nalopen en goedkeuren van het Care-rapport; Klantportaal (het adres van Mijn DZT en de mail via de relay).

## Open vragen

Geen.
