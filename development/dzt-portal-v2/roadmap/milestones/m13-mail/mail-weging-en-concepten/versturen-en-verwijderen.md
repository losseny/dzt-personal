# Feature: Concepten versturen, verwijderen en herstellen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Op zijn eigen klik verstuurt een gebruiker één concept of gooit hij één Gmail-concept weg; een verwijderd concept zet hij terug. Herstelkopieën gaan na dertig dagen weg. Bij concepten controleert het portaal de adressen.

## Vervangt uit v1

- MLW-35 - Verstuur: één concept versturen op de eigen klik
- MLW-36 - Verwijder: één Gmail-concept weggooien op de eigen klik
- MLW-37 - Herstel: een verwijderd concept terugzetten
- MLW-38 - De herstelkopieën na dertig dagen wissen
- MLW-39 - Adrescontrole bij concepten

## Stand in v1

Aan; Verstuur vraagt Access, de eigenaar en een eigen toestemming; Verwijder dezelfde sloten plus de kluis.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- knelpunt 1: Geen eigen routes; de module zit verspreid over de facade
- knelpunt 3: Staat in het geheugen van het proces
- knelpunt 4: Namen, adressen en domeinen hard in de code
- knelpunt 16: Bestaande Gmail-concepten zijn niet te herleiden bij Verstuur buiten de stapel

## Hangt af van

De conceptenstapel (deze module); de toestemming via de agendakoppeling; Drive en de geheimen voor het token; Offertes (Sales) verstuurt ook via Verstuur.

## Open vragen

Wie in v2 mag versturen en verwijderen: in v1 alleen de eigenaar.
