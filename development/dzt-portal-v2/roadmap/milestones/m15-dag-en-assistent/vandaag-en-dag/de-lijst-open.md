# Feature: De lijst Open: wat er vandaag te doen is

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Vandaag en dag](../../../../v1/modules/command-kantoor-en-assistent/vandaag-en-dag/vandaag-en-dag.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De eigenaar ziet in Open alles wat te doen is, in groepen en op rang: mail met context en de kern, tickets en stille klanten, uren en facturen, de volgende afspraak en wat Chief deed. Ruis en herhaalmails vallen weg. Het dashboard geeft alles in één oogopslag.

## Vervangt uit v1

- VND-01 - De lijst Open opbouwen op de server
- VND-02 - Te doen: ontdubbelen en de rang
- VND-03 - Ruis en herhaalmails uit Open
- VND-04 - De weging binnen een rang
- VND-05 - De groepen van Open
- VND-06 - Tickets, stil en Nieuw van een klant, met Laat
- VND-07 - Uren en facturen op Open
- VND-08 - Context en de kern per mail
- VND-11 - Volgende afspraak, wat gelezen is en wat Chief deed
- VND-12 - Het scherm Open in Command
- VND-14 - Het dashboard in één oogopslag

## Stand in v1

Aan; het scherm Open in Command wordt doorgestuurd. De kern per mail staat achter `mail.weging` (uit); facturen alleen voor de eigenaar; het dashboard alleen via de koppeling met Claude.

## Wat anders moet dan in v1

- De afbakening besloot: Vandaag en dag gaat mee, maar anders. In v1 is het grotendeels gebouwd rond de dag van de eigenaar.
- knelpunt 1: Alles voor één persoon
- knelpunt 3: Herkenning met woordenlijsten
- knelpunt 4: Veel staat in het geheugen van het proces
- knelpunt 5: Een kring tussen Open, het Kantoor en de dag
- knelpunt 6: Schermen die weg zijn of worden, staan nog in de code
- knelpunt 8: Herhaalmail: Klaar sluit alleen de nieuwste
- knelpunt 9: Wat Chief vandaag deed telt `mail_actie` zonder eigenaar
- knelpunt 10: Het dashboard leest de stand als tekst
- knelpunt 12: Ongefilterd bij een leesfout

## Hangt af van

DZT Mail, Werk (tickets), Uren, Facturen, de signalen (regels-en-ketens) en het Kantoor (kantoor-motor), deze milestone.

## Open vragen

Voor wie in het team komt dit in v2, nu het in v1 alleen voor de eigenaar is? Nog niet besloten.
