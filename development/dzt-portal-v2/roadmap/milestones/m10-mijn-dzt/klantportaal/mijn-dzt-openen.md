# Feature: Mijn DZT openen: welke klant en wat hij ziet

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant opent Mijn DZT en ziet alleen zijn eigen klant, of als integrator ook zijn eindklanten, met het menu, contact en zijn account. Een klant met alleen offertes en contracten ziet minder. De eigenaar kan vooraf meekijken en het team kan meekijken.

## Vervangt uit v1

- KPO-01 - Het portaal laden: alles in één verzoek
- KPO-02 - Welke klant: het klantaccount en de integrator met eindklanten
- KPO-03 - Voorvertoning door de eigenaar en meekijken door het team
- KPO-04 - Alleen offertes en contracten; de offertefase
- KPO-25 - Menu, contact en het account in het portaal

## Stand in v1

Achter de flag `klantportaal` (false). Alleen offertes staat per klant in de kolom `portaal_alleen_offertes` (false).

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 6: Meekijken staat op drie plekken met verschillende eisen`
- `knelpunt 12: Een route en kolom zonder scherm`
- `knelpunt 13: Alles lezen en daarna weglaten`
- `knelpunt 14: Namen en adressen hard in de code`

## Hangt af van

De klantlogin; Klanten; Identiteit (de rol klant).

## Open vragen

Geen.
