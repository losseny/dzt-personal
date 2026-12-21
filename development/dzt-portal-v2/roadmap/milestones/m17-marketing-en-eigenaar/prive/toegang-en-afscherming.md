# Feature: Toegang tot de onderdelen van de eigenaar

> **Status:** gepland
> **Milestone:** [Milestone 17: Marketing en de onderdelen van de eigenaar](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [Privé](../../../../v1/modules/prive/prive/prive.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Alleen de eigenaar](../../../afbakening/prive.md); [drie portalen](../../../drie-portalen.md), besluit van 21 december 2026 over de schermen van de eigenaar

## Wat de gebruiker kan

De eigenaar ziet de privé-onderdelen in het menu en kan ze openen; ieder ander, ook een andere admin en de agent, ziet ze niet en komt er niet in. De beheerder zet de onderdelen per stuk aan of uit.

## Vervangt uit v1

- PRV-01 - Toegang en menu van de privé-onderdelen
- PRV-02 - De privé-schakelaars zetten met een script

## Stand in v1

Beide staan aan. De eigenaar is in v1 een recht plus een vast e-mailadres; de schakelaars worden alleen met een script gezet.

## Wat anders moet dan in v1

- De afbakening besloot: Privé gaat mee zoals het is, in het algemene portaal; alle vijf onderdelen (Groei, Fit, Verbouwing, Financiën en Strategie) gaan mee, afgeschermd met rollen en rechten.
- In v1 is de eigenaar een e-mailadres in de code; in v2 wordt het een rol (drie portalen, open punt 3).
- knelpunt 2: Het menu-item Verbouwing staat er altijd.
- knelpunt 9: Verschillende sloten per onderdeel.
- knelpunt 13: Een vlag die de inventaris niet vindt.

## Hangt af van

Identiteit (rollen en rechten, het recht van de eigenaar); Schil (het menu van het portaal); Uitrol en bewaking (de scripts en de back-up).

## Open vragen

Hoe de privé-onderdelen in v2 buiten de bedrijfsback-up blijven of juist meegaan: in v1 verschilt dat per onderdeel (knelpunt 9).
