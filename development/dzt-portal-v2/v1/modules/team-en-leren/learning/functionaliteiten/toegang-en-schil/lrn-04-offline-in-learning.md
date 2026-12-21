# LRN-04 Learning zonder verbinding

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de schil van Learning, de eigen route en een geopend stuk blijven op het toestel staan om zonder verbinding te lezen. Lukt het laden niet, dan toont Learning de kennisartikelen die op het toestel staan (zie LRN-49).
- **Stand in v1:** alleen als de server `portaal_offline: true` in `GET /api/ik` meegeeft (`learning.js:17-25`); dat hangt aan de flags `portaal.offline`, `portaal.offline.team` en `portaal.offline.account:<id>` (`server.mjs:664`). Zonder die stand gooit Learning de caches `dzt-portaal-aan` en `dzt-learning-1` weg (`learning.js:20`) `[gecontroleerd]`.
- **Wie:** de gebruiker zelf, alleen voor zijn eigen gegevens.
- **Schermen:** alle schermen van Learning; de servicewerker `learning/sw.js` (`/learning-sw.js`, `server.mjs:1213`).
- **Routes, functie of taak:** `dztOffline.pagina` met de paden `/api/ik`, `/api/learning`, `/api/learningkennis` en `/api/learning/<id>` (`learning.js:14`); `offlineLearning` (`learning.js:17-25`); de schilwerker in `learning/sw.js:8-13`.
- **Regels:**
  - Niet op het toestel: de CEO-route, de route of een stuk van iemand anders (meekijken krijgt `?als=1` en past niet in de paden) en wat een begeleider van zijn stagiairs ziet (`learning.js:9-14`, `learning.js:15`).
  - Zonder verbinding en met een fout van de server (geen status, 401 of 502 en hoger) opent de kennisbank uit de kopie (`learning.js:191-195`).
  - De werker registreert met scope `/learning` op het portaal en `/` op het eigen adres (`learning.js:23`). Lukt het laden van de schilwerker niet, dan installeert de werker toch, zodat de herinnering blijft (`learning/sw.js:14-23`).
- **Gegevens:** Cache-opslag van de browser (`dzt-learning-1`, `dzt-portaal-aan`); de kopieën beheert `dzt-schil.js` (module Schil).
- **Toets:** `portaal/toets.mjs:465` leest `learning/sw.js` (module Home); in `learning/toets.mjs` geen blok over offline gevonden.
- **Zekerheid:** `[gecontroleerd]` voor wat in `learning.js` en `learning/sw.js` staat; hoe `dztOffline` de kopie bewaart en verloopt, staat in `dzt-schil.js` en is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offlineLearning`, `dztOffline.pagina` | `learning.js:17`, `learning.js:14` |
| De schilwerker en de push in de werker | `learning/sw.js:9`, `learning/sw.js:25` |
