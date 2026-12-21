# Feature: Pushberichten naar een toestel

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [achtergrond-en-ai](../../../../v1/modules/platform/achtergrond-en-ai/achtergrond-en-ai.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Een teamlid krijgt een pushbericht op een aangemeld toestel, met een link naar het juiste scherm. Er zijn stille uren en rust. Een vraag aan jou in de mail kan een push geven.

## Vervangt uit v1

- ACH-28 - Eén pushbericht versturen naar één toestel
- ACH-29 - De inschrijving van een toestel keuren
- ACH-30 - VAPID-sleutels maken en laden
- ACH-31 - Stille uren en rust
- ACH-32 - Push bij een vraag aan jou in de mail
- ACH-33 - De link naar Command in een melding

## Stand in v1

Versturen werkt alleen met VAPID-sleutels. De stille uren staan aan. De push bij een vraag in de mail staat achter de flag cc.push.vraag (uit) en gaat nooit naar de eigenaar.

## Wat anders moet dan in v1

- Gaat mee, maar anders: het raamwerk voor achtergrondtaken, de weg naar het AI-model, het namenfilter en push horen bij de kern eronder (afbakening).
- knelpunt 33: Het dagbudget van de vraag-push telt alle rijen in `push_bericht` van die dag
- knelpunt 34: Een bericht dat tussen vastleggen en versturen strandt, komt niet meer
- knelpunt 35: Een onzekere afloop wordt nooit opnieuw geprobeerd
- knelpunt 36: De vlag en de stille uren worden één keer per ronde gelezen
- knelpunt 37: De stille uren staan vast in de code
- knelpunt 38: Een melding gaat naar alle toestellen van een persoon
- knelpunt 39: De module heeft geen eigen route om een toestel aan te melden
- knelpunt 40: Het bijwerken van `verlopen` en `laatst_ok` doet elke aanroeper van `stuurPush` zelf
- knelpunt 41: Het adres van Command staat hard in de code
- knelpunt 42: De ontvanger "eigenaar" wordt herkend aan een e-mailadres
- knelpunt 43: Nieuwe VAPID-sleutels maken alle aangemelde toestellen onbruikbaar

## Hangt af van

De geheimen voor de VAPID-sleutels (geheimen-en-koppelingen); het aanmelden van een toestel gebeurt in andere modules (mail-kern, learning, uren); de servicewerker die de melding toont (command).

## Open vragen

Geen.
