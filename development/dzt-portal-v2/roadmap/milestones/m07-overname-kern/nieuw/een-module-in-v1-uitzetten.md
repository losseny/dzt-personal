# Feature: Een module in v1 uitzetten en doorsturen naar v2

> **Status:** gepland
> **Milestone:** [m07-overname-kern](../m07-overname-kern.md)
> **Module in v1:** geen, nieuw werk
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [de overgang](../../../overgang.md)
> **Geschreven door:** Claude, 21 december 2026 (voorstel)

## Wat de gebruiker kan

Zodra een module in v2 draait met de gegevens uit v1, gaat hij in v1 uit en komt wie hem in v1 opent in v2 terecht. Per module schrijft dan nog maar één systeem.

## Wat anders moet dan in v1

- Besloten: v1 blijft voor nu alleen lezen; later wordt het langzaam overgenomen, zodra de meeste kernmodules in v2 zitten ([de overgang](../../../overgang.md), besluit 4). Deze feature vraagt dus een wijziging in v1.
- Wat v2 nog uit v1 moet lezen zolang een andere module niet over is, gaat via een eigen laag, alleen lezen ([de database](../../../opbouw/database.md)).

## Hangt af van

De feature "De gegevens van de kernmodules verhuizen van v1 naar v2".

## Open vragen

- Bevriest een module in v1 zodra v2 hem overneemt? Dat is niet besproken met Dennie ([de overgang](../../../overgang.md), open vraag 2).
- Wie past v1 aan om een module uit te zetten?
