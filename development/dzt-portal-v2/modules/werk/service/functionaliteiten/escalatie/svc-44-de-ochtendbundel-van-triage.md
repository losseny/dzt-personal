# SVC-44 De ochtendbundel van Triage

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat buiten werktijd binnenkwam en telt, meldt de trigger niet meteen; op de eerstvolgende werkdag vanaf 08:00 komt er één regel per techlead met het aantal open tickets zonder eigenaar per klant.
- **Stand in v1:** aan; geen eigen flag; draait in de taak `support-escalatie`, ook als de escalatie uit staat (`server.mjs:2147-2153`). `[gecontroleerd]`.
- **Wie:** de rol techlead krijgt de regel (`werk/escalatie.mjs:199`).
- **Schermen:** het belletje (inbox), pad `#open`.
- **Routes, functie of taak:** `triageOchtend` (`werk/escalatie.mjs:188-202`); de melding overdag doet de trigger `werkitem_triage_inbox` (`migraties/1456-triage-filter.sql:9-22`).
- **Regels:** alleen op een werkdag tussen 08:00 en 18:00 en één keer per dag (vaste sleutel) (`werk/escalatie.mjs:189-191`). Het venster: van 18:00 op de vorige werkdag tot 08:00 vandaag (`werk/escalatie.mjs:192-196`). Alleen tickets die tellen en niet van een klant met Paraat of All-in (die meldden zich al) (`werk/escalatie.mjs:196`). Geen push en geen mail (`werk/escalatie.mjs:186`). Overdag meldt de trigger een nieuw triageticket alleen als het telt; een golf monitoringtickets binnen 10 minuten is één regel (`migraties/1456-triage-filter.sql:3-5`, `migraties/1456-triage-filter.sql:11-21`).
- **Gegevens:** leest `werkitem`, `klant`, `care_contract`, `inbox`; schrijft `inbox`.
- **Toets:** `werk/toets-escalatie.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `triageOchtend` | `werk/escalatie.mjs:188` |
| trigger `werkitem_triage_inbox` | `migraties/1456-triage-filter.sql:9` |
