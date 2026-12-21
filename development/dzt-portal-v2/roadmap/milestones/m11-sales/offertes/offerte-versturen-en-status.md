# Feature: Een offerte versturen, de status bijhouden en verwijderen

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [offertes](../../../../v1/modules/sales/offertes/offertes.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Wie offertes mag schrijven zet een offerte klaar in Gmail; het portaal herkent wanneer hij verstuurd is. Hij wisselt de status, maakt een nieuwe versie of verwijdert een offerte.

## Vervangt uit v1

- OFF-18 - Status wisselen en een nieuwe versie
- OFF-20 - Klaarzetten in Gmail
- OFF-21 - Verstuurd herkennen in Gmail
- OFF-24 - Een offerte verwijderen

## Stand in v1

Aan. Er wordt nooit zelf verstuurd: alleen een concept in Gmail.

## Wat anders moet dan in v1

- Gaat mee, maar anders, in het algemene portaal (afbakening).
- `` knelpunt 1: Vier kaarten staan achter een `//` ``
- `knelpunt 3: Verwijderen kan vastlopen op andere modules`
- `knelpunt 12: Het keuzemenu in de lijst mist vervallen`

## Hangt af van

Mail (Gmail-concepten en Verzonden); Facturen, projecten en Mijn DZT (wat aan een offerte vastzit bij verwijderen).

## Open vragen

Geen.
