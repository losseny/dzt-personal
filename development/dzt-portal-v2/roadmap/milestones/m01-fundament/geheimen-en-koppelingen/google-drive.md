# Feature: Bestanden in Google Drive

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [geheimen-en-koppelingen](../../../../v1/modules/platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Het portaal meldt zich aan bij Google en bewaart bestanden in Drive: het zoekt of maakt een map, uploadt een bestand en vraagt bestanden met hun mappad op. Oude back-ups en codekopieën gaan naar de prullenbak en de nieuwste back-up kan worden teruggehaald.

## Vervangt uit v1

- GEH-11 - Aanmelden bij Google en de toestemming bewaren
- GEH-12 - Een toegangstoken van Google ophalen en onthouden
- GEH-13 - Een map in Drive zoeken of maken
- GEH-14 - Een bestand naar Drive uploaden
- GEH-15 - Bestanden van een soort met hun mappad opvragen
- GEH-16 - Oude back-ups op Drive naar de prullenbak
- GEH-17 - Oude codekopieën op Drive naar de prullenbak
- GEH-18 - De nieuwste back-up van Drive halen

## Stand in v1

Staat aan. Andere modules gebruiken deze functies, onder meer de back-up.

## Wat anders moet dan in v1

- Gaat mee, maar anders: de geheimenstore van v1 hangt aan Windows (afbakening).
- knelpunt 12: Een `POST` naar Drive wordt niet herhaald
- knelpunt 13: Het Client-secret staat in elk Google-geheim
- knelpunt 19: `lijstMetPad` haalt alle mappen op die het token ziet

## Hangt af van

Geheimen veilig bewaren; sleutels en toestemmingen vastleggen; de back-up (uitrol-en-bewaking).

## Open vragen

Geen.
