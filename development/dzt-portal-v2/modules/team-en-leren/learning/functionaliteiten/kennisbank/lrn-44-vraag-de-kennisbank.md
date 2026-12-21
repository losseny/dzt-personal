# LRN-44 Vraag de kennisbank

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een zoekopdracht stuurt de collega op zijn tik zijn vraag met de best passende artikelen naar het model. Het antwoord geeft stappen met het nummer van het artikel waar ze vandaan komen; onder het antwoord staan links naar die artikelen.
- **Stand in v1:** achter `learning` en `learning.kennis` `[gecontroleerd]`.
- **Wie:** iedereen behalve het agent-account (`learning/kennis.mjs:357`). Vraag DZT roept dezelfde route aan (`vraagdzt/vraag.mjs:142`, module Assistent en gesprek).
- **Schermen:** `#kennis`, de knop Vraag de kennisbank bij een zoekvraag van minstens vier tekens (`learning.js:1089-1101`, `learning.js:1134-1136`).
- **Routes, functie of taak:** `POST /api/learningkennisvraag` (`learning/kennis.mjs:406-425`); `kennisPrompt`, `recordTekst`, `keurKennisAntwoord` (`learning/kennis.mjs:320-353`).
- **Regels:**
  - Vraag 4 tot 1000 tekens; hooguit acht artikel-ids, die de zoekfunctie van de schil kiest; de server leest de artikelen zelf (`learning/kennis.mjs:410-415`, `learning.js:1135`).
  - Zonder gevonden artikel gaat de Eerste hulp mee (`learning/kennis.mjs:416`).
  - Hooguit 30 vragen per persoon per dag (`learning/kennis.mjs:313`, `learning/kennis.mjs:412-413`).
  - Het model mag alleen uit de records putten, geen links; elk record hooguit 6000 tekens stappen, zonder beeldregels (`learning/kennis.mjs:314`, `learning/kennis.mjs:320-343`).
  - Keuring: 20 tot 8000 tekens, geen link (`learning/kennis.mjs:346-353`).
  - De vraag wordt buiten de transactie bewaard, ook als het mislukt; dan 503 (`learning/kennis.mjs:420-423`).
  - Geen bon (`server.mjs:1116`).
- **Gegevens:** leest `kennis_item`; schrijft `kennis_vraag`.
- **Toets:** `learning/toets.mjs:895`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/learningkennisvraag'` | `learning/kennis.mjs:406` |
| `kennisPrompt`, `recordTekst`, `keurKennisAntwoord` | `learning/kennis.mjs:320`, `learning/kennis.mjs:339`, `learning/kennis.mjs:346` |
| `kennisVraag`, `kennisAntwoord` | `learning.js:1089`, `learning.js:1098` |
