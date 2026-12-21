# LRN-32 Het stageverslag als PDF

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met één knop maakt de stagiair zijn stageverslag voor school als PDF: een voorblad met naam, begeleider, school en hoeveel onderdelen klaar zijn, een inhoud en per werkproces de ingevulde onderdelen. Begeleider en eigenaar kunnen dezelfde PDF maken voor de stagiair die ze zien.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de stagiair zelf (`GET /api/learningstagepdf`); de eigenaar of de begeleider van die stagiair (`GET /api/learningstagepdf/:id`); nooit de agent (`learning/routes.mjs:310`, `learning/routes.mjs:316-320`).
- **Schermen:** `#stage`, knop Maak de PDF (`learning.js:755-756`).
- **Routes, functie of taak:** `GET /api/learningstagepdf` (`learning/routes.mjs:308-313`); `GET /api/learningstagepdf/:id` (`learning/routes.mjs:314-324`); `stageHtml`, `tekstHtml` (`learning/stage.mjs:330-405`); `maakPdf` uit `factuur_pdf.mjs` (module Facturen).
- **Regels:** gemaakt uit de stand van nu, nooit bewaard (`learning/routes.mjs:306-307`). De bestandsnaam is `stageverslag-<datum>.pdf` (`learning/routes.mjs:312`). Een hint tussen haakjes direct onder een kopje valt weg; alles wordt ge-escaped (`learning/stage.mjs:328-344`). Een onderdeel met alleen het sjabloon toont "Nog niet ingevuld" (`learning/stage.mjs:355`).
- **Gegevens:** leest `learning.stage`, `learning.profiel`, `gebruiker`.
- **Toets:** `learning/toets.mjs:516`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningstagepdf'`, `'GET /api/learningstagepdf/:id'` | `learning/routes.mjs:308`, `learning/routes.mjs:314` |
| `stageHtml`, `tekstHtml` | `learning/stage.mjs:348`, `learning/stage.mjs:330` |
