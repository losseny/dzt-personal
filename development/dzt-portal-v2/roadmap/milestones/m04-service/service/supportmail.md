# Feature: Supportmail wordt ticket

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Een mail aan support wordt een ticket; ruis wordt herkend en een klantmail op een gesloten ticket heropent het. Wat geen ticket werd, staat onder Overig en kan alsnog een ticket worden. Het team bekijkt de intake in de schaduw, zet een antwoord klaar en een beheerder laat een droogloop draaien.

## Vervangt uit v1

- SVC-29 - Mail wordt ticket: de intake
- SVC-30 - Ruis herkennen
- SVC-31 - Heropenen bij een klantmail
- SVC-32 - Overig op support en Toch ticket
- SVC-33 - De intake in de schaduw bekijken
- SVC-34 - Antwoord klaarzetten
- SVC-65 - Droogloop van de intake

## Stand in v1

De intake staat in de schaduw; ruis herkennen hoort erbij. Heropenen achter `werk.intake.heropen` en antwoord klaarzetten achter `werk.antwoord`, beide met beginwaarde uit; de droogloop is handmatig.

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- De afbakening besloot: de brug met Linear en de triage van Linear vervallen als Linear wordt opgezegd; de eigen intake van supportmail blijft.
- knelpunt 4: Klant en apparaat op woorden
- knelpunt 5: Twee wegen voor supportmail
- knelpunt 16: Een fout in de koppeling geeft tickets zonder klant
- knelpunt 23: De droogloop van de intake rekent anders dan de intake

## Hangt af van

Tickets maken en afhandelen (deze module), DZT Mail (milestone 13) voor de mailboxen en Klanten (milestone 2) voor de klant bij een afzender.

## Open vragen

Geen.
