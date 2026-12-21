# Feature: Amex-afschrijvingen koppelen aan ritten

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Ritten en reiskosten](../../../../v1/modules/uren-en-reizen/ritten-en-reiskosten/ritten-en-reiskosten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

De eigenaar leest het Amex-afschrift in. Ritten worden vanzelf aan een afschrijving gekoppeld; wat overblijft koppelt de eigenaar met de hand.

## Vervangt uit v1

- RIT-21 - Amex inlezen
- RIT-22 - Ritten vanzelf aan een Amex-afschrijving koppelen
- RIT-23 - Amex met de hand koppelen

## Stand in v1

Alles staat aan; vanzelf koppelen heeft geen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Ritten en reiskosten gaat mee zoals het is; de module hangt aan Uren (het reisuur bij een klantuur).
- knelpunt 17: Amex-rechten in de migratie worden niet gebruikt

## Hangt af van

Bank en AMEX (Milestone 12); Een bon inleveren en bijhouden van Declaraties voor bonnen met Amex.

## Open vragen

Geen.
