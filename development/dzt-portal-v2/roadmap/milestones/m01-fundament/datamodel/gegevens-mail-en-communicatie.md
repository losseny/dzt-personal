# Feature: De gegevens van mail en communicatie

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [datamodel](../../../../v1/modules/platform/datamodel/datamodel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [overgang](../../../overgang.md)

## Wat de gebruiker kan

Het portaal bewaart de mailboxen en gesprekken, concepten en handtekeningen, de weging en regels van de mail, de koppeling van mail aan werk en de inbox met chat, eigen todo, delen en bellen.

## Vervangt uit v1

- DAT-34 - Mail: mailboxen, gesprekken en de koppeling met Gmail
- DAT-35 - Mail: concepten, handtekeningen en versturen
- DAT-36 - Mail: bakken, weging, regels en acties
- DAT-37 - Mail aan werk: projecten, tickets, ketens en todo's
- DAT-38 - Inbox, chat, eigen todo, delen en bellen

## Stand in v1

Alle tabellen in deze groep staan aan.

## Wat anders moet dan in v1

- V2 krijgt een eigen datamodel (overgang.md, besluit 1); de tabellen van v1 zijn de bron voor het verhuizen van de gegevens (afbakening).
- De gegevens van v1 in deze groep worden overgezet naar het eigen datamodel van v2; de inhoud en de schermen horen bij de modules die ze gebruiken.
- knelpunt 16: Tabellen zonder gevonden gebruik

## Hangt af van

Migraties; de gegevens van het platform (stamdata en rechten).

## Open vragen

Geen.
