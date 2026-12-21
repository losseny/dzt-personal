# Feature: De schil van Werk: menu, adressen en meldingen

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Werk-scherm](../../../../v1/modules/werk/werk-scherm/werk-scherm.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Iedereen met toegang opent Werk op elk adres en krijgt een menu dat past bij zijn rechten. Elk adres leidt naar het goede scherm, met Terug en Volgende, hulp en uitleg en een melding als een scherm niet laadt. Een collega deelt een link naar een scherm; tekst wordt veilig als Markdown getoond.

## Vervangt uit v1

- WSC-01 - De Werk-schil op elk adres
- WSC-02 - Starten: account, rechten en naam
- WSC-03 - Het menu: tabbalk, lade en zijbalk
- WSC-04 - Van adres naar scherm: de router
- WSC-05 - Meldingen als een scherm niet laadt
- WSC-06 - Terug, Volgende en Naar Command
- WSC-07 - Hulp en uitleg
- WSC-08 - Het blad en de lade sluiten, naar de inhoud
- WSC-09 - Een link delen met een collega
- WSC-11 - De api van het scherm: time-out, sleutel en aanmelding
- WSC-12 - Markdown veilig tonen
- WSC-13 - Gedeelde bouwstenen van het scherm

## Stand in v1

Aan.

## Wat anders moet dan in v1

- De afbakening besloot: Werk-scherm wordt samengevoegd. In v2 is het geen eigen module; de schermen horen bij Service en Projecten.
- knelpunt 1: Eén script voor de schermen van veel modules
- knelpunt 2: De router is één lange keten van voorwaarden
- knelpunt 4: Een ticket dat niet bestaat via `#id/<n>` kan "staat (nog) niet aan" zeggen
- knelpunt 8: Elke wisseling van scherm vraagt de timer op
- knelpunt 9: Adressen en namen hard in het script
- knelpunt 10: Dezelfde lijst twee keer
- knelpunt 12: Hulp noemt niet alle schermen

## Hangt af van

Het fundament: inloggen, rollen en het menu (milestone 1).

## Open vragen

Geen.
