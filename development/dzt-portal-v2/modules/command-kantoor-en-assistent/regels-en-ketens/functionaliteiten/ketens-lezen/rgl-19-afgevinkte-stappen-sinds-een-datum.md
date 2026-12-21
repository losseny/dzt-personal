# RGL-19 Afgevinkte stappen sinds een datum

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van de zakelijke stappen die sinds een datum zijn afgevinkt of op Klaar staan, met de naam van de keten, de datum en de eigenaar. Ook als tool in de koppeling met Claude.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`ketens/routes.mjs:101`).
- **Schermen:** geen scherm; MCP-tool `ketenstappen_lezen` (`mcp-tools.mjs:276-279`).
- **Routes, functie of taak:** `GET /api/ketens?stand=klaar&sinds=JJJJ-MM-DD` (`ketens/routes.mjs:104-113`).
- **Regels:**
  - `sinds` moet `JJJJ-MM-DD` zijn, anders 400 (`ketens/routes.mjs:106`).
  - Niet te lezen: 502 (`ketens/routes.mjs:108`).
  - Een stap telt met Domein `DZT`, `Afgevinkt` of status `Klaar`, `Laatste beweging` op of na `sinds` en een keten die niet `Privé` is (`ketens/routes.mjs:110-111`).
- **Gegevens:** rijen uit RGL-16.
- **Toets:** `ketens/toets-db.mjs:66`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het deel `stand=klaar` | `ketens/routes.mjs:104` |
| `ketenstappen_lezen` | `mcp-tools.mjs:276` |
