# Feature: De eigen voordeur

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [uitrol-en-bewaking](../../../../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [uitgangspunten](../../../uitgangspunten.md)

## Wat de gebruiker kan

Een beheerder zet een eigen server neer als voordeur voor het adres van het klantportaal, in plaats van de tunnel. De server luistert dan op een tweede adres alleen voor verzoeken van de voordeur.

## Vervangt uit v1

- UIT-33 - De eigen voordeur inrichten met Caddy en WireGuard
- UIT-34 - De tweede luisteraar voor de voordeur

## Stand in v1

Klaargezet, nog niet ingericht volgens de documentatie; de tweede luisteraar staat uit zolang de configuratie leeg is.

## Wat anders moet dan in v1

- Gaat mee, maar anders: starten, uitrollen, back-up en bewaking worden opnieuw ingericht voor de nieuwe techniek en voor on-prem (afbakening).
- knelpunt 27: De voordeur begrenst de body op 1 MB

## Hangt af van

De server starten en afsluiten (server).

## Open vragen

Geen.
