# Feature: De ketens in de eigen database

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Regels en ketens](../../../../v1/modules/command-kantoor-en-assistent/regels-en-ketens/regels-en-ketens.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 1)

## Wat de gebruiker kan

De ketens en stappen staan in de database van het portaal in plaats van in Notion. Een beheerder importeert ze uit het Notion-archief en leest de schakelaars, de droogloop en de schaduw na.

## Vervangt uit v1

- RGL-32 - Ketens en stappen in PostgreSQL
- RGL-33 - Import en overstap uit het Notion-archief
- RGL-34 - Schakelaars, droogloop en schaduw nalezen

## Stand in v1

De opslag in PostgreSQL staat achter `ketens.postgres` (uit). Import en nalezen gaan met de hand.

## Wat anders moet dan in v1

- De afbakening besloot: de ketens gaan mee, met de redenering van eis 1 (herzien op 21 december 2026, voorstel van Claude).
- Het inlezen uit Notion vervalt; de gegevens uit het Notion-archief verhuizen mee (afbakening, notion-archief).
- knelpunt 1: De ketens staan in de vorm van Notion
- knelpunt 2: De flag `ketens.postgres` wordt op twee plekken op een ander moment gelezen
- knelpunt 4: Dezelfde database-id op twee plekken
- knelpunt 5: Namen en adressen hard in de code

## Hangt af van

De gegevens uit het Notion-archief en Klanten (`crm_pagina` als opslag).

## Open vragen

De afbakening laat open dat er over de ketens nog anders kan worden beslist.
