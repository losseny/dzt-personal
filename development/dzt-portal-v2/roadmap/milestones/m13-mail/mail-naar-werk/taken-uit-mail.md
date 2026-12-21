# Feature: Projecttaken uit mail (de mailronde)

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail naar werk](../../../../v1/modules/mail-en-communicatie/mail-naar-werk/mail-naar-werk.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

De mailronde leest op werkdagen in vaste tijdvakken de zakelijke mail en zet wat DZT moet doen als projecttaak in een project. Het model geeft een oordeel en de code keurt het. De eigenaar ziet die taken in Projecten onder Uit mail en verplaatst een taak naar een ander project. Een beheerder zet de mailronde aan, in de schaduw of uit.

## Vervangt uit v1

- MLN-01 - De mailronde in een tijdvak
- MLN-02 - Welke gesprekken: filter en ontdubbelen
- MLN-03 - Het oordeel van het model en de keuring
- MLN-04 - Een projecttaak wegschrijven
- MLN-05 - Uit mail in Projecten
- MLN-06 - Een taak uit mail naar een ander project verplaatsen
- MLN-07 - De schakelaars van de mailronde op de server

## Stand in v1

De mailronde draait in de schaduw (flag `mail.ronde` false, `mail.ronde.schaduw` true); wegschrijven staat achter `mail.ronde`. Uit mail in Projecten en verplaatsen staan aan; de schakelaars zijn een opdrachtregel.

## Wat anders moet dan in v1

- De afbakening besloot: mail-naar-werk gaat mee, maar anders, in het algemene portaal.
- knelpunt 1: Twee soorten schakelaars voor hetzelfde patroon
- knelpunt 2: Namen en vaste waarden in de code
- knelpunt 3: De to-do-controle van de mailronde leest alleen de tabel
- knelpunt 4: Een tijdvak telt als gedaan zodra hij begint
- knelpunt 5: Het venster van de mailronde is hooguit drie dagen
- knelpunt 6: Een collega herkend aan zijn voornaam
- knelpunt 7: Uit mail op het scherm en de route verschillen in wie mag

## Hangt af van

Mail-kern (de mail en de facade); de weging uit mail-weging-en-concepten; Projecten (projectstappen en het scherm Uit mail); de AI-aanroep.

## Open vragen

Geen.
