# Feature: Het systeem en de documentatie in Mijn DZT

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant ziet zijn apparaten per plek op een tekening, de netwerktekening met switchpoorten en kabels, de documenten en de volledige systeemdocumentatie als PDF. Na een code ziet hij een gemarkeerd wachtwoord van een login. Het team importeert de kabellijst van een project.

## Vervangt uit v1

- KPO-19 - System: apparaten per plek, tekening met stippen en modelfoto
- KPO-20 - Netwerktekening, switchpoorten en kabels
- KPO-21 - De kabellijst van een project importeren
- KPO-22 - Documentation: documenten, links, rapporten en een document als webpagina
- KPO-23 - De volledige systeemdocumentatie als PDF
- KPO-24 - Logins voor de klant en het wachtwoord na de code

## Stand in v1

Achter de flag `klantportaal` (false). De kabelimport staat achter de flag `werk` (false).

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 2: Wachtwoord tonen werkt ook bij alleen offertes`
- `knelpunt 5: De kabelimport staat bij het portaal, met andere rechten dan het scherm`
- `knelpunt 9: Plafonds geteld in de audit`

## Hangt af van

Mijn DZT openen; Projectdocumenten en Projectuitvoering; Klanten (rapporten).

## Open vragen

Hoort de kabelimport (KPO-21) in v2 bij Mijn DZT of bij de documentatie van een project? Knelpunt 5 noemt dat de kabels ook bij de documentatie van Werk horen.
