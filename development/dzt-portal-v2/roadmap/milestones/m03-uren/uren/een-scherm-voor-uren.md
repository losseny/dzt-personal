# Feature: Eén scherm voor uren, ook op de telefoon

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker opent zijn uren op één plek, ziet zijn week in één beeld met wat er nog ontbreekt, zet zijn eigen instellingen en vindt hulp en een knop voor feedback. Het scherm werkt ook als app op het beginscherm van de telefoon. Iedereen met eigen uren.

## Vervangt uit v1

- URN-26 - De Uren-app als eigen schil
- URN-27 - Mijn week: het weekbeeld
- URN-43 - Instellingen in de Uren-app
- URN-44 - Hulp, feedback en links naar andere schillen
- URN-45 - Het scherm Uren in Command

## Stand in v1

De Uren-app staat aan en is op de eigen host het enige scherm. Het scherm Uren in Command is doorgestuurd.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 1: Twee schermen met verschillende mogelijkheden voor hetzelfde uur
- knelpunt 10: De rol stagiair op `app.dztechnologies.dev`
- knelpunt 12: Dezelfde regel op meerdere plekken
- knelpunt 17: Een tabel zonder gebruik in de gelezen code

## Hangt af van

Verlof toont zich in het weekbeeld (Milestone 8, Verlof). De meldingen per toestel horen bij de feature Herinnering, meldingen en schakelaars.

## Open vragen

Geen.
