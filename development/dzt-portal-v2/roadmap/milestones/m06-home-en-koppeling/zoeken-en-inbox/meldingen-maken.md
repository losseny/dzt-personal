# Feature: Meldingen die de modules maken

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Zoeken en inbox](../../../../v1/modules/schil-en-home/zoeken-en-inbox/zoeken-en-inbox.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een module maakt een melding voor een medewerker via één functie. Een medewerker krijgt een melding als een collega hem noemt met @voornaam, bij een taak of ticket op zijn naam, bij een opmerking of bericht, uit Uren, Learning en Projecten en als een fase over de streefdatum gaat.

## Vervangt uit v1

- ZOE-15 - Een melding maken: de functie `inbox_meld`
- ZOE-16 - Een collega noemen met @voornaam
- ZOE-17 - Melding bij een taak of ticket op je naam
- ZOE-18 - Melding bij een opmerking of bericht
- ZOE-19 - Meldingen uit Uren, Learning en Projecten (migratie 1105)
- ZOE-20 - Melding bij een fase over de streefdatum

## Stand in v1

Alles staat aan; de melding bij een fase over de streefdatum loopt via de taak `inbox-fases`.

## Wat anders moet dan in v1

- De afbakening besloot: Zoeken en inbox gaat mee zoals het is.
- knelpunt 16: De lijst van soorten en apps staat op vier plekken
- knelpunt 17: De sleutel is vrije tekst met een afspraak
- knelpunt 18: Wie de wijziging deed, is alleen bekend binnen de mutatielaag
- knelpunt 19: @voornaam werkt op het eerste woord van de naam
- knelpunt 20: Een e-mailadres staat hard in een triggerfunctie
- knelpunt 24: Drie modules schrijven rechtstreeks in `inbox`

## Hangt af van

De achtergrondtaken (Milestone 1); Projecten (Milestone 2), Uren (Milestone 3), Service (Milestone 4), Learning (Milestone 16).

## Open vragen

Geen.
