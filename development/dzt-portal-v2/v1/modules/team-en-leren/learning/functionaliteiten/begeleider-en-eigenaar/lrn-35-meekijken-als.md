# LRN-35 Meekijken als een ander

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar, een begeleider of een beoordelaar opent het startscherm van een ander zoals die het ziet, alleen lezen, met een balk "Je kijkt mee als ...".
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de eigenaar: iedereen met een profiel; een begeleider: zijn eigen stagiairs; een beoordelaar: de deelnemers van zijn losse opdracht (alleen die opdracht). Niet de agent en niet zichzelf (`learning/routes.mjs:286-298`).
- **Schermen:** `#als/<id>` en de deelschermen `stuk`, `week0`, `extra`, `stage` (`learning.js:167-183`); de chips in `#overzicht` (`learning.js:692-699`).
- **Routes, functie of taak:** `GET /api/learningals/:id` (`learning/routes.mjs:289-304`); een stuk via `GET /api/learning/:id?als=1` (`learning.js:15`).
- **Regels:**
  - Hetzelfde startscherm, gebouwd met dezelfde code, maar herhaling, reflectie-antwoord en eigen vragen worden niet eens gelezen (`learning/routes.mjs:192`, `learning/routes.mjs:300`).
  - Elke handeling geeft in de schil "Je kijkt mee: alleen lezen" (`learning.js:200`).
  - Zonder recht 404 met de tekst "Hier kun je niet meekijken" (`learning.js:171`).
- **Gegevens:** leest de tabellen van LRN-05 voor die ander.
- **Toets:** `learning/toets.mjs:402`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningals/:id'` | `learning/routes.mjs:289` |
| `alsScherm`, `alsPre`, `echt` | `learning.js:167`, `learning.js:166`, `learning.js:165` |
