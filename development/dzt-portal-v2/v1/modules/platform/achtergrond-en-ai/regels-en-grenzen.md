# Achtergrond en AI: regels en grenzen

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de module altijd afdwingt of nooit doet, los van één functionaliteit.

## Sloten en toegang

- De enige route (`GET /api/achtergrond`) is alleen voor de eigenaar (`server.mjs:687`).
- Er is geen route en geen scherm om de stand van de AI-route of van het privacyfilter te zetten; dat kan alleen met een script op de server dat de database opent met de rol `eigenaar` (`ai-route.mjs:217`, `privacyfilter.mjs:263`).
- Er is geen route om een achtergrondtaak te starten, te stoppen of te wijzigen (`achtergrond.mjs:244`: het register geeft alleen `elke`, `ronde`, `lijst` en `bewaar`; `server.mjs:686-696`).
- De ontvanger van een pushbericht is geen invoer: `pushRonde` leidt hem af uit de rechten op de mailbox en het toestel is eerder door de persoon zelf aangemeld (`push.mjs:6`, `push.mjs:127`, `push.mjs:141`).

## Audit

- De module schrijft geen rijen in `audit_event`: in de vier bronbestanden komt geen aanroep van `audit` voor (gezocht in `achtergrond.mjs`, `ai-route.mjs`, `privacyfilter.mjs`, `push.mjs`).
- Een wijziging van de stand van de route of het filter laat alleen `gewijzigd` op de rij in `instelling` achter (`ai-route.mjs:218`, `privacyfilter.mjs:266`).

## Wat in het log mag

- Van een mislukte ronde alleen de taaknaam en een code, nooit de melding van de fout (`achtergrond.mjs:165-171`).
- Van een mislukt bewaren alleen de code, één keer per soort fout (`achtergrond.mjs:222-223`).
- Van een aanroep van het model alleen getallen en codes (`achtergrond.mjs:99-101`).
- Van de route alleen standen en codes; de sleutel staat niet in het log, de code of de instelling (`ai-route.mjs:9-10`, `ai-route.mjs:105`, `ai-route.mjs:127`).
- Van het filter alleen de stand en tellingen, nooit een naam of tekst (`privacyfilter.mjs:18`, `privacyfilter.mjs:204`).
- Van push alleen codes; de tekst van een melding komt nergens terug (`push.mjs:8`, `push.mjs:77`).

## Nooit twee keer

- Nooit twee rondes van dezelfde taak tegelijk via het register (`achtergrond.mjs:147`); gewekt tijdens een ronde geeft precies één ronde erna (`achtergrond.mjs:176`, `achtergrond.mjs:208`).
- `legVast` is idempotent op het tijdstip (`achtergrond.mjs:238`).
- Een pushbericht wordt eerst vastgelegd en dan verstuurd; de sleutel persoon, gesprek en versie houdt het op één (`push.mjs:148-151`, `migraties/117-push-vraag.sql:21`).
- Een pushbericht met een onzekere afloop wordt niet opnieuw gestuurd (`push.mjs:9`, `push.mjs:84`).

## Privacy en het model

- Met het filter `aan` gaat er bij een fout van het filter niets naar het model (`privacyfilter.mjs:205`); zonder geladen lijst faalt elke aanroep (`privacyfilter.mjs:233`, `privacyfilter.mjs:242`).
- De sleutel van codes naar waarden bestaat alleen in het geheugen tijdens één aanroep (`privacyfilter.mjs:136`, `privacyfilter.mjs:211-215`).
- De eigen namen, het eigen domein, de gebruikers op het eigen domein en de merken uit de catalogus worden nooit een code (`privacyfilter.mjs:27-28`, `privacyfilter.mjs:225`, `privacyfilter.mjs:229`).
- De route `max` krijgt nooit een API-sleutel mee, ook niet uit de omgeving van het proces (`ai-route.mjs:61-66`, `ai-route.mjs:98`).
- Vanaf de stand `max` is er geen terugval naar een betaalde route (`ai-route.mjs:16`, `ai-route.mjs:95`).
- Onderzoek met WebSearch gaat nooit via `bedrock` (`kantoor/motor.mjs:197`, `ai-route.mjs:11`).
- Met de stand `uit` start geen aanroep van het model (`ai-route.mjs:94`).
- Bij een taak wordt nooit een bedrag bewaard; het bedrag van de CLI staat alleen als rekenwaarde in de meetregel (`achtergrond.mjs:86`, `achtergrond.mjs:99-100`).

## Push

- Stil buiten 08:00 tot 20:00 Nederlandse tijd voor wie `stilUur` of `werkStil` gebruikt (`push.mjs:16`, `push.mjs:101`).
- Alleen `https` en alleen bekende pushdiensten als endpoint (`push.mjs:90-91`).
- Hooguit twee knoppen in een melding (`push.mjs:73`).
- Voor de vraag-push: hooguit 3 per ronde en 12 per dag (`push.mjs:16`, `push.mjs:123`, `push.mjs:145`).
