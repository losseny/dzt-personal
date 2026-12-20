# ACH-05 Het oordeel per taak: rood, oranje, groen of grijs

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de stand van een taak rekent het register een kleur en een reden: `rood` (hangt, loopt niet meer of fout na het laatste succes), `oranje` (een fout in de laatste 24 uur), `groen` (gedraaid) of `grijs` (nog nooit gedraaid).
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** de kleur en de reden staan in ACH-13.
- **Routes, functie of taak:** geen eigen route; `waarom(t, nu, start)` (`achtergrond.mjs:121-127`), `oordeel(t, nu, start)` (`achtergrond.mjs:130-134`), `lijst()` (`achtergrond.mjs:228-231`).
- **Regels:**
  - `hangt`: de taak is bezig en dat duurt langer dan het grootste van drie intervallen en 10 minuten (`achtergrond.mjs:122`).
  - `stil`: de taak is actief, niet bezig, heeft een interval, het proces draait langer dan de marge en de laatste poging, het laatste succes en de laatste fout zijn alle ouder dan die marge. De marge is het grootste van twee intervallen en 10 minuten (`achtergrond.mjs:123-124`).
  - `fout`: er is een fout en geen succes daarna (`achtergrond.mjs:125`).
  - `oranje`: geen van die drie en de laatste fout is korter dan 24 uur geleden (`achtergrond.mjs:132`).
  - `start` is het tijdstip waarop `maakAchtergrond` werd aangeroepen (`achtergrond.mjs:137`).
  - `lijst()` geeft per taak alle velden plus `actief`, `oordeel` en `waarom`, gesorteerd op naam (`achtergrond.mjs:228-231`).
- **Gegevens:** leest de stand in het geheugen; schrijft niets.
- **Toets:** `achtergrond.mjs:286-336`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `waarom`, `oordeel` | `achtergrond.mjs:121`, `achtergrond.mjs:130` |
| `lijst` | `achtergrond.mjs:228` |
