# Feature: De weg naar het AI-model

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [achtergrond-en-ai](../../../../v1/modules/platform/achtergrond-en-ai/achtergrond-en-ai.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [assistent](../../../assistent.md)

## Wat de gebruiker kan

Elke module die het AI-model aanroept, gaat via een route met een vaste stand en een terugval als de eerste weg faalt. De beheerder kiest per route het model, kan de AI helemaal uitzetten en kan een route proeven.

## Vervangt uit v1

- ACH-15 - De standen van de AI-route en de omgeving per route
- ACH-16 - De route laden bij de start en elke tien minuten
- ACH-17 - Een aanroep van het model via de route, met terugval
- ACH-18 - De AI uit: elke aanroep geeft meteen ai_uit
- ACH-19 - Het model per route kiezen
- ACH-20 - De proef van een route
- ACH-21 - De route zetten vanaf de opdrachtregel

## Stand in v1

Staat aan; zonder instelling is de stand max. De AI helemaal uit kan, maar de stand begint daar niet op. De proef en het zetten van de route kunnen alleen vanaf de opdrachtregel op de server.

## Wat anders moet dan in v1

- Gaat mee, maar anders: het raamwerk voor achtergrondtaken, de weg naar het AI-model, het namenfilter en push horen bij de kern eronder (afbakening).
- knelpunt 13: De sleutel van de instelling past niet op de controle uit de migratie
- knelpunt 14: Een nieuwe stand werkt pas na de volgende ronde
- knelpunt 15: Een gevraagde route zonder sleutel wordt stil `max`
- knelpunt 16: De stand kan alleen vanaf de opdrachtregel op de server worden gezet
- knelpunt 17: De id's van de modellen staan vast in de code
- knelpunt 18: De terugval hangt af van het einde van een foutcode
- knelpunt 19: De configuratiemap van de API-route staat in de tijdelijke map van het systeem
- knelpunt 20: De melding van een terugval gebruikt één geheugenplek voor alle aanroepers
- knelpunt 21: De proef staat in het bestand van de route maar heeft geen toets op het starten van de CLI

## Hangt af van

De geheimen voor de toegang tot het model (feature Geheimen veilig bewaren van geheimen-en-koppelingen).

## Open vragen

Geen.
