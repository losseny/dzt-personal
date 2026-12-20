# ACH-24 Codes terugzetten, ook in tekst die nog binnenstroomt

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het antwoord van het model worden de codes weer de oorspronkelijke waarden. Voor tekst die nog binnenkomt blijft een halve code aan het eind achterwege tot hij af is.
- **Stand in v1:** aan als functie; via ACH-25 alleen in de stand `aan`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `zetTerug(tekst, sleutel)` (`privacyfilter.mjs:172-181`), `zetTerugDeel(tekst, sleutel)` (`privacyfilter.mjs:183`). Rechtstreekse aanroepen buiten de module: `werk/troubleshoot.mjs:195`, `vraagdzt/vraag.mjs:146`.
- **Regels:**
  - Een code wordt ook herkend met spaties binnen de haken, met een spatie in plaats van het streepje laag en in kleine letters (`privacyfilter.mjs:52`, `privacyfilter.mjs:176`).
  - Een code die niet in de sleutel staat blijft staan. Is hij van een bekende soort, dan telt hij als `onbekend` (`privacyfilter.mjs:177`).
  - Het antwoord is `{ tekst, onbekend }` (`privacyfilter.mjs:180`).
  - `zetTerugDeel` haalt het begin van een code aan het eind van de tekst weg voordat de codes worden teruggezet (`privacyfilter.mjs:183`).
  - Witruimte binnen een naam komt als één spatie terug (`privacyfilter.mjs:143`).
- **Gegevens:** geen.
- **Toets:** `privacyfilter.mjs:302-304`, `privacyfilter.mjs:337-349`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetTerug`, `zetTerugDeel` | `privacyfilter.mjs:172`, `privacyfilter.mjs:183` |
