# Feature: Je dag: het moment, het dagplan en het overzicht

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Vandaag en dag](../../../../v1/modules/command-kantoor-en-assistent/vandaag-en-dag/vandaag-en-dag.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De eigenaar ziet Je dag: het moment en de soort dag, het dagplan, het werkblok met zijn zaak, Let op, Misschien vergeten, een korte opening en het overzicht van deadlines, team, verstuurd en lopende zaken. Privé-titels blijven afgeschermd. Chief krijgt zijn context uit de dag; de denktank denkt mee.

## Vervangt uit v1

- VND-22 - Het moment van de dag en de dagsoort
- VND-23 - Het dagplan
- VND-24 - Privé-titels in Je dag
- VND-25 - Je dag uit code: Let op, Misschien vergeten en de zin
- VND-26 - Het overzicht: deadlines, team, verstuurd en lopende zaken
- VND-27 - Het scherm Je dag
- VND-28 - Het oude scherm Vandaag
- VND-36 - Het werkblok met zijn zaak
- VND-44 - Chiefs context uit de dag
- VND-45 - De denktank
- VND-60 - De Je dag-kaart: samenvatting, Let op en Misschien vergeten
- VND-66 - De korte opening op Je dag

## Stand in v1

Aan; het scherm Je dag wordt doorgestuurd, het oude scherm Vandaag en de Je dag-kaart zijn niet in beeld. De denktank staat achter `dag.denktank` (aan).

## Wat anders moet dan in v1

- De afbakening besloot: Vandaag en dag gaat mee, maar anders. In v1 is het grotendeels gebouwd rond de dag van de eigenaar.
- knelpunt 1: Alles voor één persoon
- knelpunt 5: Een kring tussen Open, het Kantoor en de dag
- knelpunt 6: Schermen die weg zijn of worden, staan nog in de code
- knelpunt 19: Commentaar midden in een aanroep in `jedag.js`
- knelpunt 20: Code van `jedag.js` die niet in beeld komt
- knelpunt 21: Namen hard in `jedag.js`

## Hangt af van

Het Kantoor (de opener van Chief, kantoor-motor) en de agenda (deze milestone).

## Open vragen

Voor wie in het team komt dit in v2, nu het in v1 alleen voor de eigenaar is? Nog niet besloten.
