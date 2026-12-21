# Feature: Poorten voor migraties en datums

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [toetsen-en-poorten](../../../../v1/modules/platform/toetsen-en-poorten/toetsen-en-poorten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Voordat er getoetst wordt, keurt de bouwpoort de namen en nummers van migraties en eist een terugdraaiscript of de regel geen-terug. Een toets mag geen nieuwe vaste datum krijgen en bij een vaste datum binnen 14 dagen volgt een waarschuwing.

## Vervangt uit v1

- TPO-11 - Bouwpoort: namen en nummers van migraties
- TPO-12 - Bouwpoort: een terugdraaiscript of de regel geen-terug
- TPO-13 - Bouwpoort: geen nieuwe vaste datum in een toets
- TPO-14 - Bouwpoort: waarschuwing bij een vaste datum binnen 14 dagen
- TPO-15 - Bouwpoort: de nulmeting van de datums vastleggen

## Stand in v1

Staat aan. De grens vanaf waar een terugscript verplicht is, ligt boven het hoogste nummer op het meetpunt.

## Wat anders moet dan in v1

- Gaat mee, maar anders: v2 krijgt de toetsen van de gekozen techniek; de poorten (geen onveilige SQL, een terugscript per migratie) blijven als regel (afbakening).
- knelpunt 4: De datumregel telt, hij vergelijkt niet
- knelpunt 5: De nulmeting van de datums is groot
- knelpunt 8: Vastleggen kent geen rem
- knelpunt 9: De ratel gaat niet vanzelf omlaag
- knelpunt 19: Namen en adressen in toetsgegevens en in een nulmeting
- knelpunt 20: De regel voor terugdraaien is nog niet geraakt

## Hangt af van

Migraties (datamodel); de toetsketen.

## Open vragen

Geen.
