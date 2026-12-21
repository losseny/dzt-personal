# Feature: DZT Regels en de regelronde

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Regels en ketens](../../../../v1/modules/command-kantoor-en-assistent/regels-en-ketens/regels-en-ketens.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 1)

## Wat de gebruiker kan

De regels staan als gegevens in het portaal. De eigenaar leest en keurt ze, ziet de treffers en de ingestelde werkstromen. Elk kwartier loopt een ronde die de regels toetst.

## Vervangt uit v1

- RGL-01 - Regels als data: lezen en keuren
- RGL-02 - De regelronde elk kwartier
- RGL-14 - De regels en hun treffers lezen
- RGL-15 - De ingestelde werkstromen

## Stand in v1

Aan; de ronde staat achter de flag `regels` (aan). De regels en hun treffers hebben geen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: DZT Regels gaat mee zoals het is.
- knelpunt 8: Eén ongeldige trigger kon de hele ronde stoppen
- knelpunt 14: Twee poorten met een andere foutcode
- knelpunt 15: De signalen zijn alleen voor de eigenaar en de lezer controleert dat zelf niet

## Hangt af van

De achtergrondtaken (achtergrond-en-ai) en de flags van het platform.

## Open vragen

Geen.
