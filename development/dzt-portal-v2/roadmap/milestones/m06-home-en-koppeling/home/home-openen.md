# Feature: Home openen als beginscherm van het portaal

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Home](../../../../v1/modules/schil-en-home/home/home.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Iedereen met toegang tot het portaal komt na het openen op Home, dat zichzelf stil ververst. In v1 heeft Home drie vormen: de oude, de nieuwe (alleen voor de eigenaar) met een wisselknop ertussen en de persoonlijke Home met Focus, Overzicht en een eigen menu. De beheerder zet de persoonlijke Home per account aan of uit met een commando op de server.

## Vervangt uit v1

- HOM-01 - Het portaal openen: de pagina, de router en de tabbalk
- HOM-02 - Home ververst zichzelf stil
- HOM-29 - Nieuwe en oude Home: twee vormen met een wisselknop
- HOM-30 - De persoonlijke Home: Focus en Overzicht
- HOM-31 - Het eigen menu van de persoonlijke Home
- HOM-36 - De schakelaar van de persoonlijke Home zetten op de server

## Stand in v1

Het openen, het stille verversen en de wisselknop staan aan; de nieuwe vorm alleen voor de eigenaar. De persoonlijke Home staat achter de flag `home.dagproef.account:<id>`, die met een commando op de server wordt gezet.

## Wat anders moet dan in v1

- De afbakening besloot: Home gaat mee, maar anders. Home is het beginscherm van het algemene portaal.
- knelpunt 1: Eén bestand voor Home en ruim twintig schermen van andere modules
- knelpunt 2: Drie vormen van Home naast elkaar, plus de rustige variant
- knelpunt 4: Home doet bij elke lading veel verzoeken, deels dubbel
- knelpunt 8: Meer dan één begrip van de eigenaar
- knelpunt 14: Tijd deels in Amsterdam, deels in de tijd van het toestel
- knelpunt 18: De persoonlijke Home leunt op de opbouw van de schil
- knelpunt 20: Keuring in de browser is per scherm anders geschreven
- knelpunt 21: Toetsen dekken de schermen niet

## Hangt af van

Identiteit en het menu van de schil (Milestone 1): Home leest `/api/ik` en bouwt op de schil.

## Open vragen

Welke van de vormen van Home in v2 blijft.
