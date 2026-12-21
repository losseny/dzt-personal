# KTM-45 Tips lezen, Maak todo en Niet nu

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet de open tips van de laatste 14 dagen. Per tip maakt hij een todo in Notion (Maak todo) of legt hem weg (Niet nu). Claude kan de tips via de koppeling lezen.
- **Stand in v1:** achter de flag `board.tips`; uit geeft 404 en de kaart blijft weg (`kantoor/tips.mjs:415`, `server.mjs:660`). `[gecontroleerd]`
- **Wie:** de eigenaar; de agent (de koppeling) mag lezen maar niet schrijven (`server.mjs:380`, `kantoor/tips.mjs:421`).
- **Schermen:** de kaart Tips op Je dag, in Groei en als scherm-blok (`tipsKaart`, `app.js:3576-3614`; `app.js:4058-4061`); de MCP-tool `board_tips` (`mcp-tools.mjs:406-414`).
- **Routes, functie of taak:** `GET /api/boardtips` en `POST /api/boardtips {id, actie: 'todo' | 'niet_nu'}` (`kantoor/tips.mjs:414-444`), geregistreerd in `server.mjs:979`.
- **Regels:** hooguit 9 tips met status open (`kantoor/tips.mjs:416`). Het verzoek mag alleen `id` en `actie` hebben (`kantoor/tips.mjs:422`). Een tip die niet open is geeft 409 (`kantoor/tips.mjs:425`). Maak todo: zonder Notion 409; lijkt de tip privé, dan 403 (`kantoor/tips.mjs:431-432`); de todo via `maakGesprekTodo` met prioriteit Medium en de markering `boardtip:<uuid>`, zodat dezelfde klik dezelfde todo geeft (`kantoor/tips.mjs:435`, `migraties/616-board-tips.sql:17`); Notion las hem niet terug geeft 502 (`kantoor/tips.mjs:437`). De databaserol van de app mag alleen `status`, `todo_id` en `gewijzigd` wijzigen en niets wissen (`migraties/616-board-tips.sql:25-28`). Audit `boardtip.todo` en `boardtip.niet_nu` (`kantoor/tips.mjs:428`, `kantoor/tips.mjs:440`).
- **Gegevens:** leest en schrijft `board_tip`; via Notion de todo.
- **Toets:** `kantoor/toets-tips.mjs:159`, `kantoor/toets-tips.mjs:219`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakTipsRoutes`, `'GET /api/boardtips'`, `'POST /api/boardtips'`, `tipsKaart`, `board_tips` | `kantoor/tips.mjs:414`, `kantoor/tips.mjs:418`, `kantoor/tips.mjs:419`, `app.js:3582`, `mcp-tools.mjs:406` |
