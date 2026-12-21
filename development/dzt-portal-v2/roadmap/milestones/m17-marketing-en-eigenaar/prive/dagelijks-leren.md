# Feature: Groei: dagelijks leren

> **Status:** gepland
> **Milestone:** [Milestone 17: Marketing en de onderdelen van de eigenaar](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [Privé](../../../../v1/modules/prive/prive/prive.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Alleen de eigenaar](../../../afbakening/prive.md); [drie portalen](../../../drie-portalen.md), besluit van 21 december 2026 over de schermen van de eigenaar

## Wat de gebruiker kan

De eigenaar volgt een leertraject: leest elke dag een stuk, geeft een antwoord en krijgt een oordeel en herhaling, stelt een vraag over een stuk, voegt eigen boeken toe en plant een denkblok in. Een korte kaart toont wat er vandaag te leren is; een weekbatch maakt de stukken. Alleen de eigenaar.

## Vervangt uit v1

- PRV-21 - Leren: het traject bekijken en een stuk lezen
- PRV-22 - Leren: gelezen, antwoord, oordeel en herhaling
- PRV-23 - Leren: eigen boeken toevoegen en weghalen
- PRV-24 - Leren: een vraag stellen over een stuk
- PRV-25 - Leren: een denkblok van 30 minuten inplannen
- PRV-26 - Leren vandaag: de korte kaart
- PRV-27 - Leren: de weekbatch maakt de stukken

## Stand in v1

Alles staat achter de flags `cc.groei` en `groei.leren` (uit). Het scherm staat in Learning, de routes in Groei.

## Wat anders moet dan in v1

- De afbakening besloot: Privé gaat mee zoals het is, in het algemene portaal; alle vijf onderdelen (Groei, Fit, Verbouwing, Financiën en Strategie) gaan mee, afgeschermd met rollen en rechten.
- knelpunt 5: Vaste paden en namen in de code.
- knelpunt 6: Staat in het geheugen van het proces.
- knelpunt 8: Een modelaanroep binnen een mutatie.
- knelpunt 10: Eén onderdeel over twee modules.

## Hangt af van

Groei: de route met coach en gewoontetracker (deze milestone); Learning (het scherm en de gedeelde leermotor); Mail naar werk (het denkblok en de modelaanroep); Kantoor-motor (onderzoek voor de vorm artikel); Vandaag en dag (Je dag).

## Open vragen

Of dagelijks leren in v2 bij Groei of bij Learning hoort: in v1 staat het over twee modules (knelpunt 10).
