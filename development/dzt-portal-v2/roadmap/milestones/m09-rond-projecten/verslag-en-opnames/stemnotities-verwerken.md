# Feature: Stemnotities verwerken

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Verslag en opnames](../../../../v1/modules/werk/verslag-en-opnames/verslag-en-opnames.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het portaal ontvangt een ingesproken notitie, maskeert wachtwoorden en sleutels en maakt er een gewone notitie van met een voorgestelde klant en project. De maker beoordeelt een tegengehouden notitie, koppelt een voorgestelde klant en ziet de gemaskeerde waarden. Wat de maker na 30 dagen niet beoordeelde, wordt gewist.

## Vervangt uit v1

- VSL-12 - Een stemnotitie ontvangen
- VSL-13 - De uitkomst van een stemnotitie opvragen
- VSL-14 - Wachtwoorden en sleutels maskeren
- VSL-15 - Een stemnotitie verwerken
- VSL-16 - Een tegengehouden notitie beoordelen
- VSL-17 - Een klantvoorstel koppelen
- VSL-18 - Gemaskeerde geheimen tonen aan de maker
- VSL-19 - Opruimen na de bewaartermijn

## Stand in v1

Aan, zonder flag; de verwerking alleen als de server een model heeft.

## Wat anders moet dan in v1

- De afbakening besloot: Verslag en opnames gaat mee zoals het is, in het algemene portaal. Op 21 december 2026 herzien: ook de Wispr-lezer, de stemnotities en de idee-recorder gaan mee.
- knelpunt 9: Stand in het geheugen
- knelpunt 11: Alle actieve klantnamen naar het model
- knelpunt 12: Geheimen in platte tekst in de database
- knelpunt 13: Wachten zonder eind
- knelpunt 14: Een stille terugval naar de ruwe tekst
- knelpunt 15: Wissen laat versies staan

## Hangt af van

Notities (milestone 15), Klanten en Projecten (milestone 2) en de achtergrond en AI (milestone 1).

## Open vragen

Geen.
