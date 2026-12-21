# Feature: Het voorstel voor het salarisbureau en de medewerker

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Payroll](../../../../v1/modules/uren-en-reizen/payroll/payroll.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een maandronde maakt een mailvoorstel aan het salarisbureau met de totalen per medewerker en per medewerker een voorstel met zijn eigen overzicht, elk met een PDF in huisstijl. De eigenaar ziet de voorstellen in Command en zet ze met een klik in Gmail; de ontvanger van de PDF-bijlage wordt gecontroleerd.

## Vervangt uit v1

- PAY-06 - De maandronde maakt de voorstellen
- PAY-07 - Het voorstel aan het salarisbureau met de totalen
- PAY-08 - Het eigen overzicht voor de medewerker
- PAY-09 - De PDF in huisstijl
- PAY-10 - Het voorstel in Command en Zet in Gmail op eigen klik
- PAY-11 - De ontvangerscontrole van de PDF-bijlage

## Stand in v1

Alles staat aan. De voorstellen staan in Command bij de mailvoorstellen; versturen doet de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: Payroll gaat mee zoals het is.
- knelpunt 1: Wie meetelt staat hard in de code
- knelpunt 3: Na het voorstel geen bijwerking
- knelpunt 8: Halve ronde en dezelfde sleutel
- knelpunt 10: `bron = 'ai'` op een regel

## Hangt af van

Wat er per verloningsmaand wordt uitbetaald (deze milestone); de mailvoorstellen en de mailbox van de eigenaar (Mail, Milestone 13); Command voor het tonen van de voorstellen (Milestone 15); de PDF van Facturen (Milestone 5).

## Open vragen

Geen.
