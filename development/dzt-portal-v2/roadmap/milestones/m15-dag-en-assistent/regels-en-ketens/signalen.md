# Feature: De signalen van de regels

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Regels en ketens](../../../../v1/modules/command-kantoor-en-assistent/regels-en-ketens/regels-en-ketens.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 1)

## Wat de gebruiker kan

De regels geven signalen: een achtergrondtaak staat rood, een AI-taak mislukt steeds, meldingen komen niet aan, een Care-contract of Care Plus loopt af, een moment van de Care-reis staat klaar, factureren na een getekende pakbon, een inkoopfactuur moet betaald of een order zit vast. De eigenaar ziet ze op Open, krijgt een urgent-push en veegt een signaal weg.

## Vervangt uit v1

- RGL-03 - Signaal: een achtergrondtaak staat rood
- RGL-04 - Signaal: een AI-taak mislukt steeds
- RGL-05 - Signaal: de meldingen komen niet aan
- RGL-06 - Signaal: een Care-contract loopt af
- RGL-07 - Signaal: een moment van de Care-reis staat klaar
- RGL-08 - Signaal: factureren na een getekende pakbon
- RGL-09 - Signaal: een inkoopfactuur moet betaald
- RGL-10 - Signaal: Care Plus van een licentie loopt af
- RGL-11 - Signaal: een order zit vast
- RGL-12 - Signalen op Open en de urgent-push
- RGL-13 - Een signaal wegvegen

## Stand in v1

Aan; op Open en de urgent-push achter de flag `regels` (aan). Alleen voor de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: DZT Regels gaat mee zoals het is.
- knelpunt 7: Een signaal bestaat als rij zonder dat een mens het ziet als de flag uit staat
- knelpunt 10: Hooguit vijf per ronde zonder volgorde
- knelpunt 15: De signalen zijn alleen voor de eigenaar en de lezer controleert dat zelf niet

## Hangt af van

Care, Inkoop, Orders en PO, project-uitvoering (pakbon en licenties), achtergrond-en-ai en Open (vandaag-en-dag, deze milestone).

## Open vragen

Geen.
