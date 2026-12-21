# WSC-08 Het blad en de lade sluiten, naar de inhoud

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het blad (het venster voor formulieren en details) en de lade sluiten met een tik ernaast. Een verborgen link Naar de inhoud brengt de focus naar het scherm zonder het adres te veranderen.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** `#blad` (`werk/werk.html:422`), `#lade` (`werk/werk.html:421`), de skip-link (`werk/werk.html:413`).
- **Routes, functie of taak:** geen route; luisteraars op `#blad` (`werk/scherm.js:5057-5063`), op de lade (`werk/scherm.js:4968`) en op de skip-link (`werk/scherm.js:111`).
- **Regels:**
  - Het blad sluit alleen als de knop van de muis of vinger ook buiten het blad werd ingedrukt en buiten het blad wordt losgelaten; tekst selecteren en naast het blad loslaten sluit niet (`werk/scherm.js:5055-5063`).
  - De lade sluit bij een tik op de sluier links ervan; Escape laat de browser doen (`werk/scherm.js:4967-4968`).
  - De skip-link zet de focus op `#main` en voorkomt dat de hash verandert, omdat de hash de router is (`werk/scherm.js:110-111`).
  - Op de telefoon is het blad een vel van onderen, met een vaste kop in een taakblad; vanaf 900 px staat het in het midden (`werk/werk.html:67-81`, `werk/werk.html:228`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Blad sluiten | `werk/scherm.js:5057` |
| Lade sluiten | `werk/scherm.js:4968` |
| Skip-link | `werk/scherm.js:111` |
