# SCH-09 Getallen die oplopen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een element met het attribuut `data-tel` telt bij het verschijnen één keer op van 0 naar zijn waarde. Met `data-uu` toont het minuten als uren en minuten.
- **Stand in v1:** aan; geen flag (`dzt-schil.js:573-588`). In de lichte stand (de standaard, SCH-03) staat meteen de eindwaarde (`dzt-schil.js:580`). `[gecontroleerd]`.
- **Wie:** geen recht.
- **Schermen:** elk scherm dat `data-tel` zet; die schermen staan in [koppelingen](../../koppelingen.md).
- **Routes, functie of taak:** geen route. `tel` (`dzt-schil.js:576-584`) op elk element dat in de pagina komt, via een `MutationObserver` (`dzt-schil.js:585-586`).
- **Regels:** één keer per element (`data-geteld`, `dzt-schil.js:577-578`). Geen animatie bij een ongeldig getal, bij de instelling minder beweging, in de lichte stand of bij 0 (`dzt-schil.js:580`). De duur is 500 ms plus 2 ms per eenheid met een maximum van 1200 ms (`dzt-schil.js:581`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden (gezocht op `data-tel` in de toetsbestanden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tel`, `kijk`, `start` | `dzt-schil.js:576`, `dzt-schil.js:585`, `dzt-schil.js:586` |
