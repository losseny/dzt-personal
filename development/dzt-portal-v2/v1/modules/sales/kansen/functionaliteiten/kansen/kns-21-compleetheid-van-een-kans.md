# KNS-21 Compleetheid van een open kans

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een balk met vier vakjes op een open kans die laat zien wat ontbreekt om hem op te volgen: een volgende stap, een kans in procenten, een contact (e-mailadres) en een laatste contact.
- **Stand in v1:** aan; alleen in het scherm. `[gecontroleerd]`.
- **Wie:** wie de kans mag lezen.
- **Schermen:** DZT Sales › kans, onder de samenvatting (`salesapp/salesapp.js:628`).
- **Routes, functie of taak:** `compleetheid` en `compleetBalk` (`salesapp/salesapp.js:527-537`); geen route.
- **Regels:** niet bij Closed of Lost (`salesapp/salesapp.js:533`). Telt vier dingen (`salesapp/salesapp.js:528-529`). Alleen lezen; schrijft niets.
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `compleetheid`, `compleetBalk` | `salesapp/salesapp.js:527`, `salesapp/salesapp.js:531` |
