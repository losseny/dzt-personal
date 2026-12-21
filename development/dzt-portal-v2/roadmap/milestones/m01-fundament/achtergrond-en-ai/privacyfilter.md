# Feature: Namen beschermen voordat tekst naar het model gaat

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [achtergrond-en-ai](../../../../v1/modules/platform/achtergrond-en-ai/achtergrond-en-ai.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Voordat een tekst naar het AI-model gaat, vervangt het filter namen en vaste patronen door codes en zet ze in het antwoord weer terug. De beheerder zet het filter uit, in de schaduw of aan en kan een tekst proeven.

## Vervangt uit v1

- ACH-22 - Namen en patronen in een tekst vervangen door codes
- ACH-23 - De schrijfwijzen van een naam en wat nooit een code wordt
- ACH-24 - Codes terugzetten, ook in tekst die nog binnenstroomt
- ACH-25 - De stap voor één modelaanroep: uit, schaduw of aan
- ACH-26 - De namenlijst laden en verversen
- ACH-27 - De stand van het filter zetten en een tekst proeven vanaf de opdrachtregel

## Stand in v1

De functie staat aan; of hij iets verandert hangt af van de instelling privacyfilter. Zonder rij staat die op uit; in de schaduw rekent het filter mee zonder iets te veranderen.

## Wat anders moet dan in v1

- Gaat mee, maar anders: het raamwerk voor achtergrondtaken, de weg naar het AI-model, het namenfilter en push horen bij de kern eronder (afbakening).
- knelpunt 22: Een naam die alleen in lopende tekst staat en in geen lijst of mailkop, blijft staan
- knelpunt 23: Valse treffers bij de vaste patronen
- knelpunt 24: Elke schrijfwijze krijgt een eigen code
- knelpunt 25: Niet elke weg naar het model gaat door het filter
- knelpunt 26: Twee regimes naast elkaar
- knelpunt 27: Alleen het serverproces heeft een geladen filter
- knelpunt 28: De namenlijst is hooguit tien minuten oud
- knelpunt 29: Met de stand `aan` en een fout van het filter gaat er niets naar het model
- knelpunt 30: Namen en woorden hard in de code
- knelpunt 31: Een naam met een aanhalingsteken, een backslash of een apenstaartje wordt overgeslagen
- knelpunt 32: De stand begint zonder rij op `uit`

## Hangt af van

De weg naar het AI-model; de namen uit de klantgegevens en de mail.

## Open vragen

Geen.
