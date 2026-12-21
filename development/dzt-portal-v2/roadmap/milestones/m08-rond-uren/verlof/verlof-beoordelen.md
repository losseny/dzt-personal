# Feature: Verlof beoordelen

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Verlof](../../../../v1/modules/uren-en-reizen/verlof/verlof.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

De eigenaar ziet de open aanvragen, keurt goed of wijst af, ziet het overzicht van het hele team en van één medewerker. De medewerker krijgt een belletje bij een aanvraag en bij de uitkomst.

## Vervangt uit v1

- VRL-08 - Aanvragen goedkeuren of afwijzen
- VRL-09 - Het teamoverzicht van de eigenaar
- VRL-10 - Het overzicht van één medewerker
- VRL-11 - Belletje bij een aanvraag en bij de uitkomst

## Stand in v1

Achter de flag `verlof` (true).

## Wat anders moet dan in v1

- De afbakening besloot: Verlof gaat mee zoals het is. In v1 is het achter een flag gebouwd op 19 december 2026; of het aan staat is onbekend.
- knelpunt 3: Geen grens aan vakantie tegen het recht
- knelpunt 5: Een beslissing is definitief
- knelpunt 8: Saldo bij gelijktijdig goedkeuren
- knelpunt 9: Het teamoverzicht leest alles
- knelpunt 13: Namen en adressen in de code

## Hangt af van

Verlof aanvragen (deze milestone); de inbox voor het belletje.

## Open vragen

Geen.
