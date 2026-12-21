# SRV-47 Het pakket: scripts, afhankelijkheden en de Node-versie

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `package.json` beschrijft het pakket: de npm-scripts waarmee alles op de server wordt gestart, getoetst en beheerd, de vijf afhankelijkheden en de Node-versie. `.nvmrc` legt de versie vast en `.gitignore` wat buiten git blijft.
- **Stand in v1:** aan.
- **Wie:** wie op de server of in een werkmap een commando draait; geen route.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `package.json`, `package-lock.json`, `.nvmrc`, `.gitignore`.
- **Regels:**
  - Het pakket heet `dzt-uren`, is `private` en gebruikt ES-modules (`package.json:2-4`).
  - Er staan 183 scripts in `scripts` (`package.json:6-188`, geteld als regels). Starten: `start` draait `node server.mjs` (`package.json:11`). De andere scripts horen bij de module van het bestand dat ze starten.
  - `toets` draait `toets-slot.mjs` met `toets-keten.mjs`; `toets:keten` is één regel met 148 keer `node` achter elkaar, met `sql-poort.mjs` en `npm audit --audit-level=critical` vooraan (`package.json:16-18`; module toetsen-en-poorten).
  - Afhankelijkheden: `@modelcontextprotocol/sdk`, `pg`, `sherpa-onnx-node`, `uqr`, `zod` (`package.json:193-199`). Twee staan op een vaste versie, drie met `^`.
  - Waar ze worden gebruikt (zoeken op de naam): `pg` in `db.mjs`, `setup.mjs`, `herstelproef.mjs`, `toetsdb.mjs` en toetsen; `sherpa-onnx-node` in `idee/spraak.mjs` en `kantoor/stem.mjs`; `uqr` in `klantportaal/login.mjs` en `eigenaarslot/slot.mjs`; `zod` en de MCP-SDK in `mcp.mjs`, `mcp-tools.mjs`, `mcp-http.mjs`, `assistent/api.mjs` en `urenmcp/mcp.mjs`.
  - `engines.node` is `>=24.19.0 <25` (`package.json:190-192`); `.nvmrc` bevat `24.19.0` (`.nvmrc:1`). De toetsketen weigert een andere hoofdversie dan `.nvmrc` (`toets-keten.mjs:18-21`).
  - `server.mjs` gebruikt zelf alleen modules van Node (`node:http`, `node:os`, `node:crypto`, `node:fs`) en eigen bestanden; er is geen webframework (`server.mjs:9-12`).
  - `.gitignore` houdt buiten git: `node_modules/`, `config.json`, `backup/`, `offertekit/pylib/`, `__pycache__/`, `kantoor-kennis/`, `logs/` (`.gitignore:1-9`).
  - Een script bevat een vast pad naar een map van een gebruiker op de server (`package.json:29`; naam niet overgenomen).
- **Gegevens:** geen.
- **Toets:** `toets-keten.mjs` (module toetsen-en-poorten).
- **Zekerheid:** `[gecontroleerd]` voor `package.json`, `.nvmrc` en `.gitignore`. Van `package-lock.json` (1464 regels) zijn alleen de eerste dertig regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Scripts | `package.json:5-189` |
| Afhankelijkheden | `package.json:193-199` |
| Node-versie | `package.json:190-192`, `.nvmrc:1` |
| Kop van het lockbestand | `package-lock.json:1-17` |
