# NAR-10 Alleen de eigenaar leest het archief

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de app van het portaal (databaserol `dzt_uren`) kan het archief niet lezen of schrijven. Alleen de eigenaarsrol
  `dzt_uren_eigenaar` kan dat; die gebruikt het script en de imports in andere modules.
- **Stand in v1:** aan; vastgelegd in de migratie.
- **Wie:** de databaserol `dzt_uren_eigenaar`.
- **Schermen:** geen scherm; de app toont het archief nergens (zoeken op `notion_archief` in `server.mjs` en `app.js` levert niets op).
- **Routes, functie of taak:** `migraties/1211-notion-archief.sql:39-43`.
- **Regels:**
  - De migratie trekt alle rechten van `dzt_uren` in op `notion_archief`, `notion_archief_bestand` en de reeks
    `notion_archief_bestand_id_seq`, alleen als die rol bestaat (`migraties/1211-notion-archief.sql:40-43`).
  - De reden in het commentaar: er staan privézaken, HR en strategie in (`migraties/1211-notion-archief.sql:4`) `[alleen documentatie]`
    voor de reden.
  - Het script opent de database als eigenaar (`notion-archief/archiveer.mjs:157`); de app opent standaard als `dzt_uren`
    (`db.mjs:13`, `db.mjs:16-20`).
  - Er is geen afscherming op rijniveau: wie de eigenaarsrol heeft, leest alles in het archief (`migraties/1211-notion-archief.sql:6-37`).
- **Gegevens:** `notion_archief`, `notion_archief_bestand`.
- **Toets:** `notion-archief/toets.mjs:13-14`; dezelfde controle staat ook in `bedrijf/toets.mjs:73` en `klanten/toets-crm.mjs:66`.
- **Zekerheid:** `[gecontroleerd]`. Of in productie nog andere rollen bij het archief kunnen is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Rechten intrekken | `migraties/1211-notion-archief.sql:40` |
| `openDb` met rol | `db.mjs:16` |
