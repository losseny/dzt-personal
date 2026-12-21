# Feature: Je wacht op, samenvatting en de stille klantzaak

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 8; [de assistent](../../../assistent.md)

## Wat de gebruiker kan

Een gebruiker ziet in Je wacht op de gesprekken waarop hij een antwoord verwacht, met vaste regels en een wachtoordeel van het model. Bij een mail staat een samenvatting. Een klantzaak die stil valt, wordt een werkitem en kan een push geven.

## Vervangt uit v1

- MLW-40 - Je wacht op: de lijst met vaste regels
- MLW-41 - Het wachtoordeel
- MLW-42 - Samenvatting per mail
- MLW-43 - De stille klantzaak

## Stand in v1

Je wacht op staat aan; het wachtoordeel staat achter `mail.weging` (false); de samenvatting achter `mail.samenvatting` (false), kort achter `mail.samenvatting.kort` (true). De stille klantzaak maakt werkitems; de push staat achter `cc.push.stil` (true) maar zonder sleutels, dus uit.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- De afbakening besloot: de weging en de concepten overlappen met de assistent die mail gaat organiseren (eis 8).
- knelpunt 3: Staat in het geheugen van het proces
- knelpunt 9: De stille klantzaak rekent maar meldt niet
- knelpunt 10: Een samenvatting die mislukt komt nooit terug

## Hangt af van

Binnengekomen mail wegen en De AI-aanroep en de dagbudgetten (deze module); Mail afhandelen (mail-kern) voor Je wacht op; het pushsysteem.

## Open vragen

Geen.
