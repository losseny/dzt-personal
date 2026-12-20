# SCH-07 Eigen bevestiging en tekstvraag

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee vensters als vervanger van `confirm()` en `prompt()`: een bevestiging met een knop en een vraag met één tekstveld. Ze openen boven een al open venster.
- **Stand in v1:** aan; geen flag (`dzt-schil.js:627-650`). `[gecontroleerd]`.
- **Wie:** geen recht; hulpfuncties.
- **Schermen:** een `dialog` op de pagina die het aanroept; aanroepers staan in [koppelingen](../../koppelingen.md).
- **Routes, functie of taak:** geen route. `window.dztBevestig(tekst, knoptekst, gevaar)` (`dzt-schil.js:643`), `window.dztVraagTekst(label, waarde)` (`dzt-schil.js:644-649`).
- **Regels:** Annuleren of Escape geeft `false` bij de bevestiging en `null` bij de vraag (`dzt-schil.js:631`, `dzt-schil.js:638`, `dzt-schil.js:643`). `gevaar` geeft de knop de klasse `btn bad solid` (`dzt-schil.js:643`). Na sluiten gaat de focus terug naar het element dat hem had (`dzt-schil.js:630`, `dzt-schil.js:638`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden (gezocht op `dztBevestig` in de toetsbestanden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vraag` | `dzt-schil.js:629` |
| `window.dztBevestig` | `dzt-schil.js:643` |
| `window.dztVraagTekst` | `dzt-schil.js:644` |
