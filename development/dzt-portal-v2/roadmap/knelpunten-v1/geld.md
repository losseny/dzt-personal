# Knelpunten van v1: Geld

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `v1/scripts/knelpunten.py`.

**Hoort bij:** [knelpunten-v1.md](knelpunten-v1.md).

Waarnemingen uit de ontleding van v1, zonder oplossing. Per knelpunt alleen de titel; de beschrijving met vindplaatsen staat in het bestand van de module.

## bank-en-amex (19)

Bron: [bank-en-amex/knelpunten.md](../../v1/modules/geld/bank-en-amex/knelpunten.md).

- 1. De module ligt verdeeld over modules van de indeling
- 2. Tekens omgekeerd tussen bank en AMEX
- 3. Een niet-sluitend bankafschrift wordt ingelezen
- 4. Koppelen alleen bij het hele bedrag
- 5. Betalingsvoorstellen kijken 400 dagen terug, hooguit 500 bijschrijvingen
- 6. Onthouden categorieën gelden ook voor privé
- 7. Een vergoede periode kan na een nieuwe import veranderen
- 8. Dubbelherkenning bij een PDF op acht tekens
- 9. Vaste kolommen in de PDF-lezer
- 10. Namen en vaste waarden in de code
- 11. Herkennen op tekst
- 12. Een recht zonder gebruik
- 13. Een route zonder scherm
- 14. Staat in het geheugen van het proces
- 15. De mail kan op `onbekend` blijven staan
- 16. De begindag schuift niet zolang er één vergoeding is
- 17. De automaat geeft het model elke zes uur open regels
- 18. Twee AMEX-totalen per maand
- 19. `toonAnalyse` controleert het recht niet zelf

## bedrijf (9)

Bron: [bedrijf/knelpunten.md](../../v1/modules/geld/bedrijf/knelpunten.md).

- 1. De opdrachtregel van de import herkent zichzelf misschien niet
- 2. Een gedeeltelijke import vervangt een volledige
- 3. De unieke sleutel kan de import laten mislukken
- 4. Vaste bronnen en namen in de code
- 5. Wat nog niet is vastgelegd, verandert niet mee
- 6. Het uitlezen hangt aan de vorm van de tekst
- 7. Ingangen naar een pagina met een slot
- 8. Twee manieren om de eigenaar te herkennen
- 9. Geen spoor van de import

## facturen (15)

Bron: [facturen/knelpunten.md](../../v1/modules/geld/facturen/knelpunten.md).

- 1. De creditnota koppelt via `volgorde`
- 2. Twee namen voor de klant op de PDF
- 3. Twee standen voor Exact
- 4. Twee vormen van dezelfde Harvest-lijst
- 5. Een GET schrijft
- 6. Bedrijfsgegevens buiten het geldslot
- 7. Klantgegevens wijzigen vanaf een uitgegeven factuur
- 8. De PDF hangt aan Chrome op een vast Windows-pad
- 9. Namen en waarden in de code
- 10. De nummerreeks hangt aan het Harvest-archief
- 11. De lijst met redenen staat twee keer
- 12. Rekenregels in het scherm
- 13. De schermen staan in een bestand van een andere module
- 14. Het slot per host verschilt
- 15. De lijst heeft geen limiet

## inkoop (16)

Bron: [inkoop/knelpunten.md](../../v1/modules/geld/inkoop/knelpunten.md).

- 1. Twee bronnen voor dezelfde factuur
- 2. De bijlage alleen voor rijen uit de weging
- 3. Twee Gmail-koppelingen
- 4. Label weg is betaald
- 5. De batch onthoudt eerdere bestanden in de audit
- 6. De lijst kapt af op 500
- 7. Geen versiecontrole bij IBAN bevestigen en project kiezen
- 8. De dubbelcontrole telt ook betaalde rijen
- 9. De leverancier hangt aan naam en domein
- 10. Entiteit zonder werking in de batch
- 11. Namen en waarden in de code
- 12. De IBAN-controle staat twee keer
- 13. Onbekend blijft onbekend
- 14. Verkoop staat in Inkoop
- 15. Het scherm staat in een bestand van een andere module
- 16. De labelronde wacht drie dagen
