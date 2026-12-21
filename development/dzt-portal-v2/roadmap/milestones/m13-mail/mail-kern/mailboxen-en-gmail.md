# Feature: Mailboxen met Gmail verbinden en mail ophalen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker wijst zijn eigen mailbox aan, verbindt die met Gmail of verbreekt de verbinding, kiest welke folders mee gaan en werkt de mail nu bij. Een beheerder wijst de supportmailbox aan en ziet de stand van elke mailbox op het scherm Mail-instellingen. De sync-ronde haalt de mail op; Verzonden en oude berichten kunnen eenmalig worden aangevuld of hersteld.

## Vervangt uit v1

- MLK-01 - Toegang tot DZT Mail: de facade `/api/v1` en de mail-actor
- MLK-02 - Mailboxen en hun stand lezen
- MLK-03 - De eigen mailbox aanwijzen
- MLK-04 - De supportmailbox aanwijzen (alleen inname)
- MLK-05 - Gmail verbinden (OAuth met bundels)
- MLK-06 - De verbinding met Gmail verbreken
- MLK-07 - Nu bijwerken
- MLK-08 - Folders kiezen om te syncen
- MLK-09 - De sync-ronde: mail uit Gmail ophalen
- MLK-10 - Verzonden eenmalig verder terug aanvullen
- MLK-11 - Het scherm Mail-instellingen in Command
- MLK-55 - Oude berichten eenmalig tekst en bijlagen herstellen

## Stand in v1

Verbinden, verbreken, folders kiezen en de sync-ronde staan achter de flag `mail.gmail` (false); verbinden kan alleen op de server zelf. Het aanvullen van Verzonden en het herstel van oude berichten zijn scripts op verzoek.

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- De afbakening besloot: het inlezen van de supportmail voor de tickets hoort bij de kern van Service.
- knelpunt 1: Twee Gmail-koppelingen naast elkaar
- knelpunt 2: Twee audittabellen
- knelpunt 3: Verbinden alleen op de server zelf
- knelpunt 4: Namen en adressen in de code
- knelpunt 11: De rol `reader` wordt nergens gegeven
- knelpunt 12: De uitsluiting van de supportmailbox op twee niveaus
- knelpunt 18: Een lezer zonder actor en zonder grant
- knelpunt 19: Eén token per mailbox voor de hele reeks, zonder grens op het aantal
- knelpunt 20: Een eenmalig script dat in de repo blijft

## Hangt af van

De rollen en rechten van het platform; de geheimen voor de tokens; Service voor de supportmail.

## Open vragen

Of de eenmalige scripts (aanvullen van Verzonden, herstel van oude berichten) in v2 nog nodig zijn.
