# PUI-13 Een punt invullen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per punt kiest de collega Goed, Niet goed of N.v.t., typt een opmerking of haalt het punt uit het rapport (en zet het terug).
- **Stand in v1:** per project en achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`; alleen zolang de oplevering niet getekend of afgerond is (`oplevering/oplevering.mjs:219`).
- **Schermen:** de drie knoppen, het veld Opmerking, de link Niet in rapport en Terugzetten op `/oplevering` (`oplevering/scherm.js:69-97`, `oplevering/scherm.js:186-188`). Elke tik gaat meteen naar de server, één tegelijk op volgorde; lukt het niet, dan gaat het scherm terug (`oplevering/scherm.js:9-11`, `oplevering/scherm.js:72-78`).
- **Routes, functie of taak:** `PUT /api/oplevering/:id/punt` (`oplevering/oplevering.mjs:333-349`).
- **Regels:**
  - Het punt moet nu in de lijst staan, anders 404 (`oplevering/oplevering.mjs:335`).
  - Uitkomst `goed`, `niet_goed`, `nvt` of leeg; opmerking hooguit 1000 tekens; `mee` true of false; zonder veld 400 (`oplevering/oplevering.mjs:337-341`).
  - Alleen de meegestuurde velden veranderen; per veld wint de laatste schrijver (`oplevering/oplevering.mjs:332`, `oplevering/oplevering.mjs:343-346`). Een taak- of offertepunt krijgt zijn rij bij de eerste wijziging (`oplevering/oplevering.mjs:342`, `oplevering/oplevering.mjs:345`).
  - Een uitkomst wijzigt geen taak (commentaar `oplevering/oplevering.mjs:10`).
  - Het antwoord geeft de nieuwe stand (`oplevering/oplevering.mjs:348`). Audit `oplevering.punt` met de sleutel en de velden (`oplevering/oplevering.mjs:347`).
- **Gegevens:** schrijft `oplevering_punt`.
- **Toets:** `oplevering/toets.mjs:135`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/oplevering/:id/punt'`, `open` | `oplevering/oplevering.mjs:333`, `oplevering/oplevering.mjs:219` |
| `punt`, `zetMee`, `schrijf` | `oplevering/scherm.js:69`, `oplevering/scherm.js:95`, `oplevering/scherm.js:11` |
