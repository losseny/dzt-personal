# Feature: Uren schrijven, wijzigen en wissen

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker legt per dag zijn gewerkte tijd vast op een project en een taak, hangt een uur aan een taak of ticket en past een uur aan of haalt het weg zolang de week open is. Wie het recht heeft, schrijft ook voor een ander. Medewerker, stagiair, manager, techlead en admin.

## Vervangt uit v1

- URN-01 - Uren van een periode lezen
- URN-02 - Een uur schrijven
- URN-03 - Een uur wijzigen
- URN-04 - Een uur wissen
- URN-05 - Een uur aan een taak of ticket hangen
- URN-28 - Een stuk schrijven of aanpassen in de Uren-app
- URN-29 - Een stuk weghalen in de Uren-app

## Stand in v1

Alles staat aan. Het scherm in Command voor een uur wijzigen is doorgestuurd; in de Uren-app staat het deel over de reis bij een stuk achter een flag.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 1: Twee schermen met verschillende mogelijkheden voor hetzelfde uur
- knelpunt 2: Aanpassen in de Uren-app is wissen plus opnieuw schrijven
- knelpunt 4: De tijd van een uur staat in de notitie
- knelpunt 6: Namen en gegevens in de code

## Hangt af van

De stamdata klanten, projecten en taken (Milestone 2); Service (Milestone 4) en de projecttaken (Milestone 2) voor het hangen aan een taak of ticket. Ritten en reiskosten schrijft de rit bij een stuk mee (zie de feature De reis bij een klantuur).

## Open vragen

Geen.
