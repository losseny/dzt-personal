# Feature: Klanten en projecten koppelen aan Notion

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [geheimen-en-koppelingen](../../../../v1/modules/platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

De eigenaar ziet op het tabblad Koppelingen welke klanten en projecten aan een pagina in Notion hangen. Het portaal koppelt automatisch op unieke naam; de eigenaar kan met de hand koppelen of ontkoppelen. Sales gebruikt de keuzelijst van kansen voor een offerte.

## Vervangt uit v1

- GEH-05 - De bron lezen en automatisch koppelen op unieke naam
- GEH-06 - De stand van de koppelingen bekijken
- GEH-07 - Met de hand koppelen of ontkoppelen
- GEH-08 - De keuzelijst van kansen voor een offerte
- GEH-09 - Een bron van Notion helemaal lezen
- GEH-10 - Namen normaliseren en unieke paren bepalen

## Stand in v1

Staat aan; de bron hangt af van de vlag crm.postgres.

## Wat anders moet dan in v1

- Gaat mee, maar anders: de geheimenstore van v1 hangt aan Windows (afbakening).
- Twijfelgeval volgens de afbakening: Notion wordt mogelijk opgezegd.
- knelpunt 5: De naam Notion klopt niet meer met de inhoud
- knelpunt 6: Id's van de bronnen staan hard in de code
- knelpunt 7: Het scherm toont een tekst zonder getal
- knelpunt 8: Rijen van het type `deal` in `externe_bron` worden niet meer ververst
- knelpunt 9: Met de hand koppelen keurt het interne object niet
- knelpunt 10: Automatisch koppelen kijkt niet naar `actief`
- knelpunt 11: Lezen bij Notion gebeurt binnen de wijzigende aanvraag
- knelpunt 14: Namen en adressen in de code

## Hangt af van

Geheimen veilig bewaren (de leessleutel); de klant- en projectgegevens; de offertes die de kansenlijst gebruiken.

## Open vragen

Gaat de koppeling met Notion mee als Notion wordt opgezegd (afbakening)?
