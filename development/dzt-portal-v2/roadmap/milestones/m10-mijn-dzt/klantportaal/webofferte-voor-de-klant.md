# Feature: De webofferte voor de klant

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant opent een offerte als webpagina, plaatst opmerkingen, kiest opties en accepteert, ook met een persoonlijke link zonder account en dan met een code per mail. Een geopende offerte blijft offline leesbaar.

## Vervangt uit v1

- KPO-48 - De webpagina van een offerte serveren
- KPO-49 - Wie de webofferte ziet
- KPO-50 - Opmerkingen op de webpagina
- KPO-51 - Keuzes indienen of de offerte accepteren
- KPO-57 - Binnenkomen met een persoonlijke link
- KPO-58 - Een code per mail bij accepteren via een persoonlijke link
- KPO-59 - Offline lezen van een geopende offerte

## Stand in v1

Het serveren staat aan; voor klant en team achter de flag `klantportaal` (false). Binnenkomen met een persoonlijke link werkt zonder flag; de code per mail staat achter `offertelink.mail` (false).

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 6: Meekijken staat op drie plekken met verschillende eisen`
- `knelpunt 10: Twee wegen voor een akkoord van de klant`
- `knelpunt 11: Script op de webpagina met het cookie van de lezer`

## Hangt af van

Een offerte als webpagina publiceren; Aanmelden bij Mijn DZT.

## Open vragen

Geen.
