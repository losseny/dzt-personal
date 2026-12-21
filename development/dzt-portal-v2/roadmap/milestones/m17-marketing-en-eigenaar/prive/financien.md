# Feature: Financiën: het financiële dashboard

> **Status:** gepland
> **Milestone:** [Milestone 17: Marketing en de onderdelen van de eigenaar](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [Privé](../../../../v1/modules/prive/prive/prive.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Alleen de eigenaar](../../../afbakening/prive.md); [drie portalen](../../../drie-portalen.md), besluit van 21 december 2026 over de schermen van de eigenaar; [eisen](../../../eisen.md), eis 7 (koppeling voor agents met rechten per rol)

## Wat de gebruiker kan

De eigenaar bekijkt een financieel dashboard met begroting, prognose en investeringspoort, zet instellingen en de begroting, markeert terugkerende posten en leest historie in uit Excel of CSV. Een korte stand staat op Je dag en op Home, de board krijgt een kwartaalstand en in het eigen gesprek kan de eigenaar het dashboard lezen en de begroting zetten. Alleen de eigenaar.

## Vervangt uit v1

- PRV-30 - Financiën: het dashboard bekijken
- PRV-31 - Financiën: instellingen zetten
- PRV-32 - Financiën: de begroting zetten en het voorstel overnemen
- PRV-33 - Financiën: de investeringspoort afvinken
- PRV-34 - Financiën: terugkerende posten markeren
- PRV-35 - Financiën: historie uit Excel of CSV inlezen
- PRV-36 - Financiën kort op Je dag en op Home
- PRV-37 - Financiën: de kwartaalstand voor de board
- PRV-38 - Financiën in het eigen gesprek (MCP)

## Stand in v1

Alles staat aan achter de flag `cc.financien` (aan); de board heeft een eigen vlag.

## Wat anders moet dan in v1

- De afbakening besloot: Privé gaat mee zoals het is, in het algemene portaal; alle vijf onderdelen (Groei, Fit, Verbouwing, Financiën en Strategie) gaan mee, afgeschermd met rollen en rechten.
- knelpunt 5: Vaste paden en namen in de code.
- knelpunt 7: Instellingen van Financiën zonder versiecontrole.
- knelpunt 9: Verschillende sloten per onderdeel.

## Hangt af van

Toegang tot de onderdelen van de eigenaar (deze milestone); Bank en Amex, Facturen, Offertes en Inkoop (de bronnen van het dashboard); Uren (inlezen van bestanden); Sales en Opvolgen (de pipeline); Vandaag en dag en Home (de korte stand); Kantoor-motor (de board); Assistent en gesprek.

## Open vragen

Geen.
