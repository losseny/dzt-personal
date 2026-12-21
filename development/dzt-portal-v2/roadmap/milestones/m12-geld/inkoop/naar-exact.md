# Feature: Facturen naar Exact doorsturen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Inkoop](../../../../v1/modules/geld/inkoop/inkoop.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar zet de mail naar Exact aan of uit. Een betaalde inkoopfactuur gaat dan vanzelf naar het inkoopadres van Exact en verhuist in Gmail naar het label voor doorgestuurd. Uitgegeven verkoopfacturen gaan op dezelfde manier naar Exact.

## Vervangt uit v1

- INK-15 - De Exact-mail aan- of uitzetten
- INK-16 - Een betaalde factuur naar Exact
- INK-17 - Labels verplaatsen bij Betaald
- INK-22 - Verkoopfacturen naar Exact

## Stand in v1

De schakelaar staat aan en kan pas aan met een adres. Inkoop naar Exact draait in de schaduw tot de schakelaar aan staat, verkoop naar Exact tot die van verkoop aan staat; labels verplaatsen werkt alleen met de sleutel `inkoopfactuur` op aan.

## Wat anders moet dan in v1

- De afbakening besloot: Inkoop gaat mee zoals het is, in het algemene portaal.
- De ontleding zegt dat verkoopfacturen naar Exact (INK-22) inhoudelijk bij Facturen horen.
- knelpunt 11: Namen en waarden in de code
- knelpunt 13: Onbekend blijft onbekend
- knelpunt 14: Verkoop staat in Inkoop

## Hangt af van

Inkoopfacturen betalen (deze module); uitgegeven facturen (Milestone 5: Facturen); de relay en de Gmail-koppelingen (Milestone 10: Mijn DZT, Care en de telefoon; Milestone 13: Mail).

## Open vragen

Moet verkoop naar Exact (INK-22) in v2 naar Facturen, waar de stand bij Exact ook wordt getoond?
