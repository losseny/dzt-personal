# Feature: Het Kantoor: bureaus, meldingen en de briefing van Chief

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-motor](../../../../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 9); [assistent](../../../assistent.md)

## Wat de gebruiker kan

De eigenaar opent het Kantoor in drie weergaven: de bureaus van de AI-medewerkers vol meldingen, de briefing van Chief en de trechter van vier weken. De eigenaar wijst een melding af of haalt haar terug, houdt een zaak open, zet rechten per medewerker, legt lessen vast en zet een antwoord klaar.

## Vervangt uit v1

- KTM-01 - Het scherm Kantoor met drie weergaven
- KTM-02 - De bureaus van de medewerkers
- KTM-03 - De briefing van Chief
- KTM-04 - Een melding afwijzen of terughalen
- KTM-05 - Van je bureau gehaald en openhouden
- KTM-06 - Rechten per medewerker en de meting
- KTM-07 - Lessen vastleggen en weghalen
- KTM-08 - De trechter van vier weken
- KTM-09 - Zet antwoord klaar

## Stand in v1

Aan; op het portaal doorgestuurd. Van je bureau gehaald staat achter de flag `kantoor.afgehandeld` (uit); een voorstel voor een les en het uitvoeren van een klaargezet antwoord alleen met `kantoor.motor`.

## Wat anders moet dan in v1

- De afbakening besloot: het Kantoor gaat mee, maar anders. De admin-agent volgt het Kantoor met Chief op (eis 9).
- knelpunt 1: Eén module met veel rollen
- knelpunt 2: Staat in het geheugen van het proces
- knelpunt 4: Namen, adressen en domeinen hard in de code
- knelpunt 8: Kopie op het toestel
- knelpunt 9: De zaak in `kantoor_bericht.over` staat onder een vaste lijst voorvoegsels

## Hangt af van

De bronnen van het portaal die de bureaus vullen: Open (vandaag-en-dag), DZT Mail, Werk, de ketens (regels-en-ketens) en Sales.

## Open vragen

Wat de admin-agent zelf mag en waarvoor een Ja nodig is: later te bepalen (assistent, open vraag 3).
