# Feature: Uitrollen en terugrollen

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [uitrol-en-bewaking](../../../../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Een beheerder rolt een nieuwe versie uit: eerst een controle die alle modules inleest, dan een back-up en een herstart. Na migraties of nieuwe rollen werkt hij bij. Gaat het mis, dan rolt hij terug naar de laatste goede commit of draait hij een migratie terug.

## Vervangt uit v1

- UIT-07 - Uitrol-controle: alle modules inlezen en koppelen
- UIT-08 - Uitrollen: controle, back-up en herstart via de taak
- UIT-09 - Bijwerken na migraties of rollen
- UIT-10 - Terugrollen naar de laatste goede commit
- UIT-11 - Een migratie terugdraaien

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: starten, uitrollen, back-up en bewaking worden opnieuw ingericht voor de nieuwe techniek en voor on-prem (afbakening).
- knelpunt 1: De uitrolmomenten staan alleen in de documentatie
- knelpunt 4: "Goed" is één keer een antwoord op health
- knelpunt 5: De uitrol-controle ziet geen fouten bij het uitvoeren
- knelpunt 6: Code en database gaan los van elkaar terug

## Hangt af van

De server als dienst starten en herstarten; back-up en herstel; migraties (datamodel).

## Open vragen

Geen.
