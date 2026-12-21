# WSC-13 Gedeelde bouwstenen van het scherm

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onderdelen die de schermen van meer modules in de schil gebruiken: iconen, datums en tijden in Nederlandse tijd, de weergave van status, prioriteit en deadline, een foto of initialen van een collega, een kiezer voor wie, een melding met Ongedaan, slepen met een greep en kaarten die ook met het toetsenbord openen.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** alle schermen in de schil.
- **Routes, functie of taak:** geen route. De onderdelen met hun plek staan hieronder.
- **Regels:**
  - Iconen als lijntekening, als element met `aria-hidden` (`werk/scherm.js:13-43`).
  - `vandaag`, `datumNL`, `tijdNL`: de datum en tijd in `Europe/Amsterdam` (`werk/scherm.js:217-219`); `uu` zet minuten om in uren en minuten (`werk/scherm.js:220`); `kb` toont een grootte in kB of MB (`werk/scherm.js:260`).
  - `STATUS`, `WACHT`, `PRIO`, `PRODUCT` en `statusTag`, `metaTags`: de namen en pillen van status, wachten op, prioriteit en deadline; een deadline voor vandaag is rood (`werk/scherm.js:187-190`, `werk/scherm.js:262-264`). `isDicht` noemt `klaar`, `geannuleerd` en `dubbel` dicht (`werk/scherm.js:10`).
  - `careEerst` zet een Care-klant voor binnen dezelfde prioriteit; `geenContract` toont één regel bij een klant zonder servicecontract, met een naam in de tekst (niet overgenomen) (`werk/scherm.js:193-198`).
  - `pop` toont de profielfoto uit `/api/profielen`, anders de initialen (`werk/scherm.js:1726-1729`).
  - `wieKiezer` maakt van een keuzelijst een rij rondjes met zoeken op naam; Enter kiest de eerste die past, Escape klapt in (`werk/scherm.js:1730-1754`).
  - `meldOngedaan` toont een melding met Ongedaan, 10000 ms (`werk/scherm.js:1719-1722`).
  - `opent` laat een kaart of rij ook openen met Enter of spatie (`werk/scherm.js:1755-1756`).
  - `sleepbaar` sleept met een greep via Pointer Events, voor muis en vinger, met een spookkaart; loslaten buiten een doel of Escape doet niets (`werk/scherm.js:1757-1830`). `toon()` ruimt een lopende sleep op (`werk/scherm.js:4989`). Het gebruik op het bord hoort bij Projecten.
  - `formBlad` en `autoBlad`: een blad met velden en Opslaan (`werk/scherm.js:1986`, `werk/scherm.js:4267`).
- **Gegevens:** geen tabellen; `GET /api/profielen` bij de start (`werk/scherm.js:5028`).
- **Toets:** `werk/toets-offline.mjs:233-239` (`isDicht` gelijk aan `DICHT` in `werk/kern.mjs`).
- **Zekerheid:** `[gecontroleerd]`; `sleepbaar` is gelezen tot regel 1775, `formBlad` en `autoBlad` alleen op hun kop.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ICOON`, `ikoon` | `werk/scherm.js:14`, `werk/scherm.js:39` |
| `pop`, `wieKiezer` | `werk/scherm.js:1729`, `werk/scherm.js:1734` |
| `meldOngedaan`, `opent`, `sleepbaar` | `werk/scherm.js:1720`, `werk/scherm.js:1756`, `werk/scherm.js:1762` |
| `formBlad`, `autoBlad` | `werk/scherm.js:1986`, `werk/scherm.js:4267` |
