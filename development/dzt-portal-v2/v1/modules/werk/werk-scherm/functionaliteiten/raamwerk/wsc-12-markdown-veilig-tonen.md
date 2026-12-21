# WSC-12 Markdown veilig tonen

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** omschrijvingen en opmerkingen (uit Linear en het portaal) worden als eenvoudige Markdown getoond: koppen, lijsten met vinkjes, vet, code, citaat en links. Al het andere blijft gewone tekst.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** waar Service en Projecten `md` of `metBijlagen` gebruiken.
- **Routes, functie of taak:** geen route; `md` en `mdInline` (`werk/scherm.js:223-259`); `metBijlagen` (`werk/scherm.js:222`).
- **Regels:**
  - Alleen DOM-elementen, nooit `innerHTML` (`werk/scherm.js:223`).
  - Een link alleen naar `http` of `https` of naar een eigen bijlage `/api/werk/<id>/bijlage?b=<n>`; een eigen bijlage heet in de tekst "bijlage" (`werk/scherm.js:225`, `werk/scherm.js:233`). Links openen in een nieuw tabblad met `rel="noopener"` (`werk/scherm.js:231`, `werk/scherm.js:233`).
  - Kop 1 en 2 worden `h3`, de rest `h4` (`werk/scherm.js:245`); `[ ]` en `[x]` in een lijst worden een leeg of vol vakje (`werk/scherm.js:248-250`); een tekst tussen drie backticks wordt een codeblok (`werk/scherm.js:242-243`).
  - De tekst van een link is ten hoogste 300 tekens om te herkennen (`werk/scherm.js:225`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MD_IN`, `mdInline`, `md` | `werk/scherm.js:225`, `werk/scherm.js:226`, `werk/scherm.js:239` |
| `metBijlagen` | `werk/scherm.js:222` |
