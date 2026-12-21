# PRV-22 Leren: gelezen, antwoord, oordeel en herhaling

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een stuk op gelezen zetten (met of zonder antwoord op de reflectievragen), het antwoord later aanpassen, "meer hiervan" of
  "minder hiervan" geven en bij een herhaalvraag kiezen tussen "wist ik" en "even terugkijken".
- **Stand in v1:** achter de flags `cc.groei` en `groei.leren` (beide false).
- **Wie:** de eigenaar.
- **Schermen:** Learning, de CEO-route (module Learning): de knoppen voor gelezen, antwoord, oordeel en herhaling (`learning.js:870`, `learning.js:920-932`) gaan via `ceoDoe` naar `POST /api/leren` (`learning.js:203-206`).
- **Routes, functie of taak:** `POST /api/leren` met precies één van `gelezen` (`groei/leren.mjs:635-640`), `antwoord`
  (`groei/leren.mjs:641-646`), `oordeel` (`groei/leren.mjs:647-652`) of `herhaal` (`groei/leren.mjs:653-661`). Het antwoord is het hele
  overzicht (`groei/leren.mjs:626-632`, `groei/leren.mjs:687`).
- **Regels:**
  - Alleen een stuk dat al aan de beurt was (`groei/leren.mjs:560-565`).
  - Antwoord hooguit 4000 tekens (`groei/leren.mjs:637`, `groei/leren.mjs:643`); gelezen blijft de eerste keer staan
    (`groei/leren.mjs:638`).
  - Oordeel `meer`, `minder` of leeg (`groei/leren.mjs:649`); het oordeel stuurt alleen de mix van vormen in de batch en komt zelf nooit
    in een prompt (`groei/leren.mjs:9-10`, `groei/leren.mjs:190`).
  - Herhaling: ronde 3 of 14, uitkomst `wist` of `terug`, alleen na gelezen (`groei/leren.mjs:655-656`); opnieuw = overschrijven
    (`groei/leren.mjs:657-658`).
  - De antwoorden gaan niet naar het model van de batch of de vraag (`groei/leren.mjs:7-10`, `groei/leren.mjs:373-376`); wel naar het
    leiderschapsrapport (PRV-28, `groei/rapport.mjs:81`).
- **Gegevens:** schrijft `personal_groei.leer_stuk` (`gelezen_op`, `antwoord`, `oordeel`) en `personal_groei.leer_herhaal`.
- **Toets:** `groei/toets.mjs:94`, `groei/toets.mjs:101`, `groei/toets.mjs:382`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/leren'` | `groei/leren.mjs:626` |
| `stukVan` | `groei/leren.mjs:560` |
| `mixVan` | `groei/leren.mjs:190` |
