# PDO-47 Documentatie via Claude

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** via de Team-MCP leest Claude de documentatie van een project in lagen (groepen, samenvatting, plekken, apparaten, gevonden op het netwerk) en werkt plekken en apparaten in één keer bij.
- **Stand in v1:** aan in de MCP binnen de groep `werk` (`urenmcp/mcp.mjs:752-793`, `urenmcp/mcp.mjs:1255-1263`); de plekken alleen met de vlag `projectdoc.punten` (`urenmcp/mcp.mjs:761`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`urenmcp/mcp.mjs:754`, `urenmcp/mcp.mjs:767`).
- **Schermen:** geen scherm; Claude.
- **Routes, functie of taak:** tools `documentatie_lezen` (`urenmcp/mcp.mjs:1255`, via `GET /api/projectdoc/:id`, `urenmcp/mcp.mjs:756`) en `documentatie_bijwerken` (`urenmcp/mcp.mjs:1260`, via `POST/PUT /api/projectdocpunt/:id`, `POST /api/projectdoc/:id` en `PUT /api/projectdocrij/:id`, `urenmcp/mcp.mjs:779-788`).
- **Regels:** lezen geeft nooit login of wachtwoord; van een toegangsregel alleen id, soort en naam (`urenmcp/mcp.mjs:757-759`). Bijwerken: 1 tot 300 plekken en apparaten samen (`urenmcp/mcp.mjs:768`); een plek op id of op nr, hetzelfde nr werkt hem bij (`urenmcp/mcp.mjs:772-781`); een apparaat op id of op soort plus naam; `plek_nr` hangt het aan een plek (`urenmcp/mcp.mjs:782-789`); een nieuw apparaat heeft soort en naam (`urenmcp/mcp.mjs:788`). Alles in één schrijfactie met `opdracht_id` (`urenmcp/mcp.mjs:770`). De keuring en de geschiedenis zijn die van de routes.
- **Gegevens:** zoals PDO-10, PDO-11, PDO-12 en PDO-27.
- **Toets:** `urenmcp/toets.mjs:567-572`.
- **Zekerheid:** `[gecontroleerd]`; `schrijf` en `intern` van de Team-MCP niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentatieLezen`, `documentatieBijwerken` | `urenmcp/mcp.mjs:752`, `urenmcp/mcp.mjs:765` |
