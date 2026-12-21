# Feature: Het schema van de database bijhouden met migraties

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [datamodel](../../../../v1/modules/platform/datamodel/datamodel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [overgang](../../../overgang.md)

## Wat de gebruiker kan

Een ontwikkelaar legt elke wijziging aan de database vast als migratie. Bij de start worden nieuwe migraties toegepast in vaste volgorde en een gewijzigde toegepaste migratie houdt de start tegen. De laatste migratie kan terug. De database kent een rol voor de app en een voor de eigenaar, met vaste standaardrechten.

## Vervangt uit v1

- DAT-01 - Migratiebestanden lezen en ordenen
- DAT-02 - Migraties toepassen
- DAT-03 - Een toegepaste migratie die op schijf is gewijzigd, breekt de start af
- DAT-04 - De laatste migratie terugdraaien
- DAT-05 - Twee databaserollen, de overname en de standaardrechten
- DAT-06 - De migratiemap keuren voor de toetsen
- DAT-07 - Vaste patronen in een migratie

## Stand in v1

Staat aan. Van de 407 migraties hebben er 62 een terugscript; de grens vanaf waar een terugscript verplicht is, ligt boven de hoogste migratie.

## Wat anders moet dan in v1

- V2 krijgt een eigen datamodel (overgang.md, besluit 1); de tabellen van v1 zijn de bron voor het verhuizen van de gegevens (afbakening).
- knelpunt 1: De meeste migraties vanaf 1190 hebben geen terugscript
- knelpunt 2: Alleen de laatste migratie kan terug
- knelpunt 3: De toetsen op terugdraaien lopen niet meer
- knelpunt 4: Code en database lopen los van elkaar terug
- knelpunt 5: Een fout in een migratie houdt de start van de server tegen
- knelpunt 6: Elke migratie draait in één transactie, zonder grens op de duur
- knelpunt 7: Een bestand met een andere naam wordt stil overgeslagen
- knelpunt 8: De volgorde van toepassen is niet de volgorde van schrijven
- knelpunt 9: De stand van productie kan afwijken van de migraties
- knelpunt 10: De rechten van de app-rol hangen af van een voorwaarde
- knelpunt 11: De huidige regel van een functie staat verspreid
- knelpunt 12: Een `CHECK` met een vaste lijst wordt telkens vervangen
- knelpunt 13: Namen en adressen staan hard in migraties
- knelpunt 17: Het mechanisme laat geen spoor in de audit
- knelpunt 18: De optie `tot` heeft geen gebruiker

## Hangt af van

Poorten voor migraties en datums (toetsen-en-poorten); de databaseverbinding in de server; uitrollen en terugrollen (uitrol-en-bewaking).

## Open vragen

Geen.
