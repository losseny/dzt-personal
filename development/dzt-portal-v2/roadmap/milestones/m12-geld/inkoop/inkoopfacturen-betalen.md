# Feature: Inkoopfacturen betalen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Inkoop](../../../../v1/modules/geld/inkoop/inkoop.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar vult de betaalgegevens van een factuur aan, bevestigt het IBAN per leverancier en ziet welke facturen klaar zijn om te betalen en welke mogelijk dubbel zijn. Hij zet de status op Gecontroleerd of Betaald of maakt die ongedaan, maakt een betaalbestand (pain.001) voor de bank en stelt het eigen IBAN en het maximum in.

## Vervangt uit v1

- INK-09 - Aanvullen: de betaalgegevens
- INK-10 - IBAN bevestigen per leverancier
- INK-11 - Klaar om te betalen en mogelijk dubbel
- INK-12 - Status zetten: Gecontroleerd, Betaald, Ongedaan
- INK-13 - Een betaalbatch maken (pain.001)
- INK-14 - Instellingen betalen: eigen IBAN en maximum

## Stand in v1

Alles staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Inkoop gaat mee zoals het is, in het algemene portaal.
- knelpunt 5: De batch onthoudt eerdere bestanden in de audit
- knelpunt 7: Geen versiecontrole bij IBAN bevestigen en project kiezen
- knelpunt 8: De dubbelcontrole telt ook betaalde rijen
- knelpunt 9: De leverancier hangt aan naam en domein
- knelpunt 10: Entiteit zonder werking in de batch
- knelpunt 11: Namen en waarden in de code
- knelpunt 12: De IBAN-controle staat twee keer

## Hangt af van

Het overzicht Inkoop (deze module). De vergoeding van AMEX in Bank en AMEX gebruikt de IBAN-controle en het betaalbestand van deze feature.

## Open vragen

Geen.
