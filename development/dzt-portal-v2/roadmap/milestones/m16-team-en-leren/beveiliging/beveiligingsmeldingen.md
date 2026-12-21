# Feature: Meldingen en mails over beveiliging

> **Status:** gepland
> **Milestone:** [m16-team-en-leren](../m16-team-en-leren.md)
> **Module in v1:** [beveiliging](../../../../v1/modules/platform/beveiliging/beveiliging.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Bij een treffer krijgt het team een belletje in de inbox en bij een kritieke of misbruikte melding een teammail. De eigenaar krijgt een dagmail. Per klant staat een mailvoorstel klaar voor het technisch contact en een klant ziet de open updates in My DZT.

## Vervangt uit v1

- BEV-12 - Belletje in de inbox bij een treffer
- BEV-13 - Dagmail aan de eigenaar
- BEV-14 - Mailvoorstel per klant aan het technisch contact
- BEV-15 - Teammail bij een kritieke of misbruikte melding
- BEV-16 - Open updates voor het tabblad Security van My DZT

## Stand in v1

Alles draait in de schaduw: alleen in de stand aan van de bot. De dagmail en het mailvoorstel staan achter hun vlag (aan), de teammail achter beveiliging.teammail (uit).

## Wat anders moet dan in v1

- Gaat mee zoals het is; in v2 is het een functie voor het team in het algemene portaal (afbakening).
- knelpunt 1: De verzender geeft een andere uitkomst dan de module verwacht
- knelpunt 8: De uiterste datum heeft per plek een ander beginpunt
- knelpunt 9: Werkdagen tellen zonder feestdagen, het mailvenster met
- knelpunt 13: Een teammail in de schaduw gaat nooit alsnog weg
- knelpunt 14: Het mailvoorstel volgt het contract van de eerste treffer

## Hangt af van

De mailrelay; de mailconcepten in Mail; de inbox; het tabblad Security van My DZT (klantportaal).

## Open vragen

Geen.
