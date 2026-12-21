# Feature: Zoeken door alle modules

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Zoeken en inbox](../../../../v1/modules/schil-en-home/zoeken-en-inbox/zoeken-en-inbox.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een medewerker zoekt in één keer door alle modules die hij mag zien, op woorden, het begin van een woord en zonder last van accenten. Hij filtert op één module; een klant en een project met dezelfde naam komen als één treffer. Buiten Command geldt de teamstand. Een rem beperkt het aantal zoekopdrachten per gebruiker.

## Vervangt uit v1

- ZOE-01 - Zoeken door alle modules
- ZOE-02 - De zoekvraag: woorden, prefix, accenten en leestekens
- ZOE-03 - Rechten per bron
- ZOE-04 - Filteren op één module
- ZOE-05 - Zoeken buiten Command: de teamstand
- ZOE-06 - De bronnen en wat per bron gevonden wordt
- ZOE-07 - Klant en project met dezelfde naam als één treffer
- ZOE-08 - De rem op zoekopdrachten per gebruiker
- ZOE-09 - Het zoekvenster in Command

## Stand in v1

Alles staat aan. Projecttaken en tickets staan achter de flag `werk`, de kennisbank achter `learning` en `learning.kennis`. Het zoekvenster van Command is binnen het portaal verborgen.

## Wat anders moet dan in v1

- De afbakening besloot: Zoeken en inbox gaat mee zoals het is.
- knelpunt 6: Het aantal bij Klanten verschilt tussen Alles en een filter
- knelpunt 7: Geen volgende pagina
- knelpunt 8: De rem zit in het geheugen van één proces
- knelpunt 9: Elke zoekopdracht start per toegestane bron een query, allemaal tegelijk
- knelpunt 10: De expressies van `DOC` en de indexen moeten letterlijk gelijk blijven
- knelpunt 11: Drie schermen voor dezelfde route, elk met eigen code
- knelpunt 12: Wat een gebruiker in Command vindt en op het portaal niet
- knelpunt 13: De link van een project verschilt per stand

## Hangt af van

Het zoekvenster in de kopbalk van de schil (Milestone 1); de modules waarin gezocht wordt, onder meer Klanten, Projecten en Service.

## Open vragen

Geen.
