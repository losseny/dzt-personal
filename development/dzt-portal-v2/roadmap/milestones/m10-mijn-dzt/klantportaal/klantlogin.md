# Feature: Aanmelden bij Mijn DZT

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant meldt zich aan met e-mail, wachtwoord en code, stelt zijn account in met een eenmalige link en krijgt bij de eerste keer, een vergeten wachtwoord of een nieuw toestel een code per mail. Hij meldt zich af. Dezelfde login geeft een bewijs aan andere apps.

## Vervangt uit v1

- KPO-34 - Aanmelden met e-mail, wachtwoord en code
- KPO-35 - Het account instellen met de eenmalige link
- KPO-36 - Eerste keer of wachtwoord vergeten: een code per mail
- KPO-37 - Een nieuw toestel zonder MFA: code per mail en bekend toestel
- KPO-42 - De sessie van Mijn DZT en afmelden
- KPO-43 - De DZT-login als uitgever voor andere apps
- KPO-44 - De klantmail: drie vaste mails, plafond en schaduw
- KPO-45 - De SMTP-relay en het beheerscript

## Stand in v1

Achter de flag `klantportaal` (false). De mails gaan pas met `klantlogin.mail` (false) en draaien tot dan in de schaduw; de sessie op `mijn.` en de relay staan aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 7: Tellingen in het geheugen`
- `knelpunt 8: Verzenden na de commit door te pollen`
- `knelpunt 16: De wachtwoordrem treft ook de klant zelf`

## Hangt af van

Identiteit (fundament); de SMTP-relay; Geheimen.

## Open vragen

Geen.
