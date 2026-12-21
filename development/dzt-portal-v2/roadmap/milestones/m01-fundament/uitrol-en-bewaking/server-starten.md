# Feature: De server als dienst starten en herstarten

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [uitrol-en-bewaking](../../../../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [uitgangspunten](../../../uitgangspunten.md)

## Wat de gebruiker kan

Een beheerder richt de server eenmalig in met rollen, database en migraties, zet hem als geplande taak neer en stopt of herstart hem. Er is een serverlog per dag, de laatste goede commit wordt vastgelegd en productie heeft een slot.

## Vervangt uit v1

- UIT-01 - De server als geplande taak inrichten en weghalen
- UIT-02 - De server stoppen en opnieuw starten
- UIT-03 - Het serverlog per dag
- UIT-04 - De laatste goede commit vastleggen
- UIT-05 - Het slot op productie
- UIT-06 - Eenmalig inrichten: rollen, database en migraties

## Stand in v1

Staat aan als script; of de taak in productie is geregistreerd is onbekend. Het serverlog per dag alleen bij een start via herstart.

## Wat anders moet dan in v1

- Gaat mee, maar anders: starten, uitrollen, back-up en bewaking worden opnieuw ingericht voor de nieuwe techniek en voor on-prem (afbakening).
- knelpunt 2: Drie wegen om de server te herstarten, elk met eigen logica
- knelpunt 3: Een herstart breekt af wat loopt
- knelpunt 7: Vaste waarden van één machine in de code
- knelpunt 8: Het adres van de eigenaar staat op drie plekken
- knelpunt 9: Alles hangt aan Windows
- knelpunt 23: Dingen in het geheugen van het proces
- knelpunt 24: `setup.mjs` geeft de rollen bij elke run een nieuw wachtwoord
- knelpunt 28: Twee taken buiten de repo
- knelpunt 29: De controle na het registreren van de taak gebruikt een andere route

## Hangt af van

De server starten en afsluiten (server); migraties (datamodel).

## Open vragen

Geen.
