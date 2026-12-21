# Bedrijf: koppelingen

**Module:** [Bedrijf](bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| facturen | Beheer zet de instelling `bedrijf` met `GET` en `PUT /api/instellingen` (recht `beheer.bedrijf`); deze module leest haar alleen | `facturen.mjs:662-686`; `bedrijf/bedrijf.mjs:93` |
| notion-archief | Vult `notion_archief`, de bron van de import | `migraties/1211-notion-archief.sql:6`; `bedrijf/toets.mjs:8` noemt `notion-archief/archiveer.mjs` |
| offertes | De pagina `/sales` met haar tabs; het scherm `toonBedrijf` staat in `sales/sales.js` | `sales/sales.js:88-101`, `sales/sales.js:148`, `sales/sales.js:155` |
| schil | Het menu-item en het actieve item | `dzt-schil.js:673`, `dzt-schil.js:695` |
| home | De tegel in de sectie Bedrijf; de kaart Bedrijfsgegevens in het portaal | `sectie/sectie.mjs:152`, `portaal/portaal.js:1935` |
| hoofdmap (`server.mjs`) | Importeert en neemt de routes op; zet de route open op het portaal | `server.mjs:158`, `server.mjs:943`, `server.mjs:301` |

Andere modules lezen de instelling `bedrijf` ook zelf, niet via deze module: onder meer `vertrekadres.mjs:79`, `facturen.mjs:165`,
`inkooporder/inkooporder.mjs:125`, `inkoop/inkoop.mjs:40`, `mail/concepten-ai.mjs:289`, `dag/routes.mjs:387`, `overstap.mjs:19`.
Niemand buiten deze module leest `bedrijf_gegeven` (zoekactie op `bedrijf_gegeven` in de repo: alleen `bedrijf/`, de migraties en `CLAUDE.md`).

## Extern

Geen. De import leest de kopie van Notion in de database, niet Notion zelf (`bedrijf/bedrijf.mjs:60-62`).

## Claude (MCP)

Geen MCP-tool van deze module gevonden (geen treffer op `bedrijf` in `inventaris/mcp-tools.md`).
