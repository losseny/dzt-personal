# PRV-42 Strategie in het eigen gesprek (MCP)

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het eigen gesprek op de eigen pc laat de eigenaar Claude de vragen, besluiten, documenten, het panel en de vaste prompt
  lezen. Ook kan Claude een vraag met advies en besluit vastleggen of een besluit zetten.
- **Stand in v1:** aan in de lokale stdio-MCP (`mcp.mjs:274`, `strategie: true`). Niet op afstand (`mcp-tools.mjs:569`).
- **Wie:** de eigenaar in het eigen gesprek.
- **Schermen:** geen; de tool verwijst naar `/portaal#strategie` (`mcp-tools.mjs:607`).
- **Routes, functie of taak:** `strategie_lezen` (`mcp-tools.mjs:572-585`) op `GET /api/strategie`; `strategie_vastleggen`
  (`mcp-tools.mjs:587-608`) op `POST /api/strategie` of `PUT /api/strategie/:id`.
- **Regels:**
  - Lezen: zoekterm 2 tot 100 tekens en status; met `documenten: true` de volle tekst van documenten en profielen; anders alleen het
    begin van een document (600 tekens) en van een adviseur naam, lens en raadplegen (`mcp-tools.mjs:580-584`).
  - Vastleggen alleen op het woord van de eigenaar; zonder keuze status `open` (beschrijving, `mcp-tools.mjs:588-591`).
  - Een nieuwe vraag krijgt altijd een `opdracht_id` (`mcp-tools.mjs:605`); met `vraag_id` is `row_version` verplicht (`mcp-tools.mjs:604`).
- **Gegevens:** via de routes: `strategie_*`.
- **Toets:** `strategie/toets.mjs:29`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `registreerStrategie` | `mcp-tools.mjs:571` |
