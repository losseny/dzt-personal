# PRV-20 Groei en leren in het eigen gesprek (MCP)

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het eigen gesprek met Claude op de eigen pc kan de eigenaar de groeiroute laten lezen, een punt afvinken, een stap op
  klaar zetten of een punt aan een afvinklijst toevoegen. Ook kan de eigenaar een leerstuk laten lezen. Claude toont het daarna op het scherm.
- **Stand in v1:** aan in de lokale stdio-MCP (`mcp.mjs:274`, `groei: true`); de routes eronder volgen `cc.groei` en voor het leerstuk
  ook `groei.leren` (beide false). Niet in de koppeling op afstand (`mcp-tools.mjs:438`).
- **Wie:** de eigenaar in het eigen gesprek; de tools roepen de routes aan als de eigenaar.
- **Schermen:** geen eigen scherm; de tools geven `scherm_toon blok groei id <stap>` of `blok leren id <stuk>` terug
  (`mcp-tools.mjs:472`, `mcp-tools.mjs:533`); Command opent dan `#groei/<id>` of `#groei/l<id>` (`app.js:3942`, `app.js:3944`).
- **Routes, functie of taak:** `groei_lezen` (`mcp-tools.mjs:474`), `groei_vinken` (`mcp-tools.mjs:486`), `groei_stap_klaar`
  (`mcp-tools.mjs:497`), `groei_punt_toevoegen` (`mcp-tools.mjs:506`), `leren_stuk_lezen` (`mcp-tools.mjs:517`); zij gebruiken
  `GET /api/groei`, `POST /api/groei`, `GET /api/leren`, `GET /api/leren/:id`.
- **Regels:**
  - Zonder gestarte route geeft lezen een melding dat de eigenaar zelf moet starten (`mcp-tools.mjs:469`).
  - Vinken, klaar zetten en een punt toevoegen alleen als de eigenaar het in het gesprek zegt (beschrijving van de tools,
    `mcp-tools.mjs:487`, `mcp-tools.mjs:498`, `mcp-tools.mjs:507`).
  - Hooguit 20 punten (`mcp-tools.mjs:511`).
  - `groei_stap_klaar` slaat de schrijfactie over als de stap al die status heeft (`mcp-tools.mjs:501-502`).
  - `leren_stuk_lezen` geeft alleen de tekst van het stuk, nooit de antwoorden (`mcp-tools.mjs:518-520`, `mcp-tools.mjs:531-533`).
- **Gegevens:** via de routes: `personal_groei.*`.
- **Toets:** `groei/toets.mjs:240`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `registreerGroei` | `mcp-tools.mjs:466` |
| `registreerGesprek` met `groei` | `mcp-tools.mjs:69-71` |
| aanroep in de lokale MCP | `mcp.mjs:274` |
