# Feature: Snel schrijven: timer, Zeg het en Zoals gisteren

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker schrijft zonder alles in te vullen: met een timer, met Ik ben bij en Klaar op de plek waar hij is, door een zin in te spreken of te typen (Zeg het) of door een dag over te nemen zoals gisteren of zoals de vorige keer. Iedereen met eigen uren.

## Vervangt uit v1

- URN-12 - Timer
- URN-30 - Zoals gisteren en Zoals vorige keer
- URN-32 - Zeg het
- URN-33 - Ik ben bij… en Klaar

## Stand in v1

Alles staat aan. De reis bij Ik ben bij en Klaar staat achter een flag. Zeg het stuurt de zin naar een taalmodel.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 9: Staat in het geheugen van het proces
- knelpunt 11: Zeg het laat stukken stil vallen

## Hangt af van

Uren vastleggen (deze milestone); de reis bij een klantuur voor het deel met de reis.

## Open vragen

Geen.
