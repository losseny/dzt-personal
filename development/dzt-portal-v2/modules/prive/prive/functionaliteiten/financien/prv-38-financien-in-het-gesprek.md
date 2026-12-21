# PRV-38 Financiën in het eigen gesprek (MCP)

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het eigen gesprek op de eigen pc kan de eigenaar het dashboard laten lezen en één regel van de begroting laten zetten.
- **Stand in v1:** aan in de lokale stdio-MCP (`mcp.mjs:274`, `financien: true`); de routes volgen `cc.financien` (true). Niet op
  afstand (`mcp-tools.mjs:539`).
- **Wie:** de eigenaar in het eigen gesprek.
- **Schermen:** geen; de tools geven `scherm_toon blok financien` terug, dat Command opent als `#financien` (`app.js:3943`).
- **Routes, functie of taak:** `financien_lezen` (`mcp-tools.mjs:543-554`) op `GET /api/financien`; `begroting_zet`
  (`mcp-tools.mjs:556-568`) op `POST /api/financien` met `{ begroting }`.
- **Regels:**
  - `financien_lezen` geeft van de maanden alleen de laatste zes (`mcp-tools.mjs:552`); elk getal met zijn bron (`mcp-tools.mjs:546-547`).
  - `begroting_zet` alleen op wat de eigenaar in het gesprek zegt, met een vaste bron (`mcp-tools.mjs:557-563`).
- **Gegevens:** via de routes: `finance.*` en de bronnen van PRV-30.
- **Toets:** `financien/toets.mjs:190`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `registreerFinancien` | `mcp-tools.mjs:542` |
