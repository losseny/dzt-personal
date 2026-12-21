# Feature: Terugkerende taken op de achtergrond

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [achtergrond-en-ai](../../../../v1/modules/platform/achtergrond-en-ai/achtergrond-en-ai.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Elke module kan een taak aanmelden die op een vast interval draait, nooit twee keer tegelijk en met een time-out. Per taak is de uitkomst, de reeks en een oordeel in kleur bekend, ook na een herstart. Een beheerder kan een ronde meteen laten draaien en het systeem ruimt elk uur op.

## Vervangt uit v1

- ACH-01 - Een taak aanmelden op een vast interval
- ACH-02 - Een ronde draaien: nooit twee tegelijk, met time-out en foutcode
- ACH-03 - Uitkomst, reeks en modelfout per ronde
- ACH-04 - De soort per taak: regel of AI
- ACH-05 - Het oordeel per taak: rood, oranje, groen of grijs
- ACH-06 - De stand bewaren en na een herstart teruglezen
- ACH-07 - Een ronde meteen wekken
- ACH-08 - Een uitkomst buiten een ronde vastleggen
- ACH-11 - Periodetaken overslaan als de AI uit staat
- ACH-12 - De stand van mail-weging uit haar stappen
- ACH-14 - Opruimen elk uur

## Stand in v1

Staat aan. Het overslaan van periodetaken werkt alleen als de AI-route op de stand uit staat.

## Wat anders moet dan in v1

- Gaat mee, maar anders: het raamwerk voor achtergrondtaken, de weg naar het AI-model, het namenfilter en push horen bij de kern eronder (afbakening).
- knelpunt 1: Een ronde die de time-out haalt, loopt door
- knelpunt 2: De stand staat in het geheugen en gaat hooguit eens per minuut naar de database
- knelpunt 3: De hele stand is één rij met één JSON-object
- knelpunt 4: Modelfout is een oordeel per ronde
- knelpunt 5: De soort per taak is een lijst met de hand
- knelpunt 6: De lijst van bestanden die de CLI starten staat vast in de toets
- knelpunt 7: `wek`, `wekNa` en `legVast` wijzen naar één register per proces
- knelpunt 8: `wekNa` kijkt hooguit 20 keer met 250 milliseconden ertussen
- knelpunt 11: `ruimOp` staat in het bestand van het register maar wist tabellen van andere modules
- knelpunt 44: Vier onderdelen in één module die elkaar weinig gebruiken
- knelpunt 45: De toetsen staan in de bronbestanden zelf

## Hangt af van

Geen andere feature van deze milestone; de rondes zelf horen bij de module die de taak aanmeldt. De stand wordt bewaard in de database (feature De gegevens van het platform van datamodel).

## Open vragen

Geen.
