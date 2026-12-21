# Feature: Een update vragen en werk overdragen

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team vraagt een collega om een update over een ticket, dev-item of projecttaak; de collega geeft die. Een overdracht van werk wordt gepland en bijgesteld; een ronde voert hem uit.

## Vervangt uit v1

- SVC-61 - Een update vragen (Vraag update)
- SVC-62 - Een gevraagde update geven
- SVC-63 - Een overdracht van werk plannen en bijstellen
- SVC-64 - Een overdracht uitvoeren (de ronde)

## Stand in v1

Lezen achter `werk`; schrijven ook achter `werk.schrijver` (beginwaarde uit), de ronde ook achter `werk.overdracht`. Een overdracht maken kan alleen via de API.

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- knelpunt 19: Een overdracht maken kan alleen via de API
- knelpunt 20: Overgeslagen werk laat geen regel na
- knelpunt 21: Een keuze in de overdracht zonder slot op de versie
- knelpunt 22: De link van een update over een dev-item gaat naar Projecten
- knelpunt 25: Verschillende tekstgrenzen voor een antwoord
- knelpunt 26: Per type werk een eigen pad

## Hangt af van

Tickets maken en afhandelen (deze module), Projecttaken (Projecten, milestone 2) en de meldingen in het belletje (milestone 6).

## Open vragen

Geen.
