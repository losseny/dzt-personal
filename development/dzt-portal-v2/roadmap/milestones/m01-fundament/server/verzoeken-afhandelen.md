# Feature: Een verzoek veilig afhandelen

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [server](../../../../v1/modules/platform/server/server.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [techniekkeuze](../../../techniekkeuze.md)

## Wat de gebruiker kan

Elk verzoek komt veilig binnen: de server levert bestanden uit, stuurt /api door naar de juiste route en voert een wijziging uit in een transactie met een idempotentiebon. Er gelden CSRF-controle, beveiligingskoppen en hooguit drie wijzigingen tegelijk; een fout wordt vertaald en gelogd.

## Vervangt uit v1

- SRV-17 - Statische bestanden serveren
- SRV-18 - De router voor /api
- SRV-19 - De mutatielaag: transactie en idempotentiebon
- SRV-20 - Hooguit drie mutaties tegelijk
- SRV-21 - CSRF-controle
- SRV-22 - Beveiligingskoppen op elk antwoord
- SRV-23 - Fouten vertalen en het logboek
- SRV-24 - Aangemelde verzoeken buiten de routetabel
- SRV-25 - Routes samenvoegen en in het proces aanroepen

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: in v2 doet het raamwerk de server, de router en het uitleveren van bestanden; wat blijft zijn de regels per adres en per rol (afbakening).
- knelpunt 1: Eén bestand draagt alles
- knelpunt 2: Routes van andere modules staan in `server.mjs`
- knelpunt 5: Een nieuwe route moet in meerdere lijsten
- knelpunt 6: De paden zonder bon zijn een losse lijst
- knelpunt 7: De grens op de body is één regel met alle uitzonderingen
- knelpunt 8: Elk statisch bestand vraagt een regel
- knelpunt 9: De router kent één vorm van pad
- knelpunt 10: Eén uitzondering staat in de router zelf
- knelpunt 11: Een verzoek dat geen route vindt, weet niet waarom
- knelpunt 12: De grens van drie mutaties is niet meegegroeid met de pool

## Hangt af van

Toegang per adres en per rol; de databaseverbinding.

## Open vragen

Geen.
