# Feature: De schermen Profiel, Instellingen, Team en Wie is waar

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Home](../../../../v1/modules/schil-en-home/home/home.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een medewerker wijzigt zijn eigen profiel, leest het profiel van een collega en koppelt in Instellingen zijn eigen agenda. Op Team ziet hij iedereen, het teambord, de eigen modus en de Morning sync. Op Wie is waar ziet hij waar collega's zijn.

## Vervangt uit v1

- HOM-37 - Het eigen profiel wijzigen
- HOM-38 - Het profiel van een collega lezen
- HOM-39 - Team: iedereen, het teambord, de eigen modus en de Morning sync
- HOM-40 - Wie is waar
- HOM-46 - Instellingen en de eigen agenda koppelen

## Stand in v1

Alles staat aan; het teambord achter het veld `teambord` in `/api/ik`.

## Wat anders moet dan in v1

- De afbakening besloot: de schermen van andere modules die in v1 in Home staan, gaan naar hun eigen module. In v2 horen Profiel, Team en Wie is waar bij Profiel en team (Milestone 16), het teambord en de Morning sync bij Chat en teambord (Milestone 14) en de agendakoppeling bij Uren (Milestone 3).
- knelpunt 1: Eén bestand voor Home en ruim twintig schermen van andere modules
- knelpunt 20: Keuring in de browser is per scherm anders geschreven

## Hangt af van

Profiel en team (Milestone 16), Chat en teambord (Milestone 14), Uren (Milestone 3).

## Open vragen

Geen.
