# Feature: MFA, passkeys en herstelcodes voor de klant

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant stelt verplicht MFA in met een wizard, met een code-app of passkey, bewaart herstelcodes en beheert zijn passkeys en aanmeldinstellingen.

## Vervangt uit v1

- KPO-38 - MFA is verplicht: de wizard in vier stappen
- KPO-39 - Herstelcodes
- KPO-40 - Passkeys: aanmelden, toevoegen en weghalen
- KPO-41 - Sign-in settings en de aangemelde inlogpagina

## Stand in v1

Achter de flag `klantportaal` (false).

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 7: Tellingen in het geheugen`

## Hangt af van

Aanmelden bij Mijn DZT.

## Open vragen

Geen.
