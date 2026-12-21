# DEC-23 De ronde elk uur

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server draait elk uur de ronde van deze module: eerst beoordelen (DEC-16), dan de dagmail (DEC-20), dan de stand en de bundel (DEC-21, DEC-22). In het log komen alleen tellingen.
- **Stand in v1:** aan; taak `declaratie-bundel` met interval `60 * 60e3` (`server.mjs:2010`); soort `regel` (`achtergrond.mjs:47`).
- **Wie:** de server; een sessie of de geplande ronde van Claude stuurt dit niet (`declaraties/bundel.mjs:17`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `bundelRonde` (`declaraties/bundel.mjs:149-159`), geïmporteerd als `declaratieRonde` (`server.mjs:47`) en aangeroepen in `server.mjs:2011`.
- **Regels:**
  - De relay is `klantRelay`, de PDF-maker `maakPdf` en de eigenaar `{ email: EIGENAAR }` (`server.mjs:2011`).
  - De dagmail alleen als de schakelaar aan staat en er een relay is (`declaraties/bundel.mjs:155`).
  - Is de bundel van de maand al buiten de schaduw vastgelegd, dan noemt de dagmail de bundel niet meer (`declaraties/bundel.mjs:153-155`).
  - Gelogd wordt alleen als er iets gebeurde: een beoordeling, een dagmail anders dan `niets`, `schaduw`, `al_gestuurd` of `stil`, of een bundel anders dan `wacht`, `leeg` of `klaar` (`server.mjs:2012`).
  - Geeft `status` terug aan de taak (`server.mjs:2013`).
- **Gegevens:** zie DEC-16, DEC-20, DEC-21, DEC-22.
- **Toets:** `declaraties/toets.mjs:65` en verder (de ronde met een nep-relay).
- **Zekerheid:** `[gecontroleerd]`. Hoe `elke` de taak plant en bewaakt, hoort bij de achtergrondtaken (`achtergrond.mjs`) en is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bundelRonde` | `declaraties/bundel.mjs:149` |
| Taak `declaratie-bundel` | `server.mjs:2008-2014` |
| Soort van de taak | `achtergrond.mjs:47` |
