# LRN-38 De CEO-route van de eigenaar

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet zijn eigen leertraject uit Groei in Learning als reis, met de roadmap uit Groei alleen lezen, een leerboekje en eigen boeken. Learning bewaart daar niets van: elke handeling gaat naar de routes van Groei. De inhoud hoort bij Privé en wordt hier niet beschreven.
- **Stand in v1:** achter de flag `learning` en de flags van Groei (`cc.groei`, `groei.leren`, volgens het commentaar `server.mjs:1015-1016`; de poort van Groei is niet gelezen) `[gecontroleerd]` voor het deel in Learning.
- **Wie:** alleen de eigenaar, niet de agent (`server.mjs:1032-1033`, `learning/routes.mjs:259-261`).
- **Schermen:** `#ceo`, `#ceo/<id>`, `#ceoboekje`, `#ceoboeken` (`learning.js:860-1007`).
- **Routes, functie of taak:** `GET /api/learningceo` (`server.mjs:1032-1036`); `ceoReis`, `ceoRoadmap` (`learning/ceo.mjs:13-48`). De schil roept ook `GET /api/leren/:id`, `POST /api/leren`, `POST /api/leren/:id/vraag` en `GET/POST /api/leren/:id/werkblok` aan (`learning.js:204-206`, `learning.js:909`, `learning.js:927`, `learning.js:940-944`); die routes horen bij Privé.
- **Regels:** `ceoReis` zet het overzicht van `GET /api/leren` om naar stations, mijlpalen en de volgende stap; geen kopie (`learning/ceo.mjs:1-5`, `learning/ceo.mjs:13-36`). Staat Groei uit, dan zonder roadmap (`server.mjs:1034-1035`). Offline staat de CEO-route niet op het toestel (`learning.js:9-10`).
- **Gegevens:** geen tabel van Learning.
- **Toets:** `learning/toets.mjs:424`, `learning/toets.mjs:436`.
- **Zekerheid:** `[gecontroleerd]` voor Learning; de routes van Groei niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningceo'` | `server.mjs:1032` |
| `ceoReis`, `ceoRoadmap`, `CEO_MIJLPALEN` | `learning/ceo.mjs:13`, `learning/ceo.mjs:41`, `learning/ceo.mjs:7` |
| `ceoStart`, `ceoStukScherm`, `ceoBoekje`, `ceoBoeken` | `learning.js:861`, `learning.js:906`, `learning.js:956`, `learning.js:971` |
