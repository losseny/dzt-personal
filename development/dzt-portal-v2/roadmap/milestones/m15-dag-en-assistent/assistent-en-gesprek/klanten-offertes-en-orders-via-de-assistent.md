# Feature: Klanten, offertes en orders via de assistent

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [assistent](../../../assistent.md)

## Wat de gebruiker kan

Via de koppeling leest of werkt een agent een klant en zijn contactpersonen bij, stelt een conceptofferte op, importeert een offerte-PDF, zet een rapport-PDF op de klantkaart, koppelt een PO en publiceert een webofferte. Alleen voor wie die rechten in het portaal heeft.

## Vervangt uit v1

- ASS-19 - Een conceptofferte opstellen en producten lezen
- ASS-20 - Een offerte-PDF importeren in twee stappen
- ASS-21 - Een rapport-PDF op de klantkaart zetten
- ASS-30 - Een klant lezen en de klantkaart
- ASS-31 - Een klantprofiel of contactpersoon bijwerken
- ASS-35 - Orders lezen, een PO koppelen en een offerte op akkoord
- ASS-36 - Een webofferte-bundel publiceren

## Stand in v1

Aan in de lokale koppeling. De klanttools zijn ook op afstand geregistreerd, maar daar krijgt de route een 404.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- knelpunt 1: Tools op afstand die altijd 404 krijgen
- knelpunt 2: Weghalen zonder de woorden waar de guard op let
- knelpunt 11: Bedrijfsregels in een toolbeschrijving

## Hangt af van

De koppeling voor agents (deze milestone); Klanten, Offertes, Orders en PO en het klantportaal.

## Open vragen

Geen.
