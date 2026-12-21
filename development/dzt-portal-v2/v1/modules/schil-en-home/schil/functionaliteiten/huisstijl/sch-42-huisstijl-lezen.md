# SCH-42 De huisstijl lezen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regels van de huisstijl, de volledige merkregels of de beschrijving van de bloksoorten opvragen als tekst, met de vermelding uit welke commit van `dzt-style` de kopie komt.
- **Stand in v1:** de route zelf heeft geen flag (`huisstijl/routes.mjs:88-96`); de MCP-tool staat achter de flags `uren.mcp` en `mcp.stijl` (beginwaarde van `mcp.stijl` is `false`, `migraties/1340-mcp-stijl.sql:37`; `urenmcp/mcp.mjs:70`, `urenmcp/mcp.mjs:127-131`). `[gecontroleerd]`.
- **Wie:** de eigen kring: geen agent-account en niet de rol agent, finance, partner, marketing, klant of kantoorscherm (`huisstijl/routes.mjs:69`, `hulp.mjs:13-14`); een ander krijgt 404.
- **Schermen:** geen scherm; alleen de API en de MCP-tool `huisstijl_lezen` (`urenmcp/mcp.mjs:1481-1485`).
- **Routes, functie of taak:** `GET /api/huisstijl?deel=regels|merkspec|blokken` (`huisstijl/routes.mjs:88`).
- **Regels:** zonder `deel` geldt `regels`; een andere waarde geeft 400 (`huisstijl/routes.mjs:90-91`). `regels` leest `huisstijl/regels.md`, `merkspec` leest `huisstijl/merkspec.md`, `blokken` geeft de vaste tekst `BLOKKEN` (`huisstijl/routes.mjs:33-42`, `huisstijl/routes.mjs:93`). Het antwoord noemt `bron` als repo, commit en datum uit `huisstijl/bron.json` (`huisstijl/routes.mjs:92`, `huisstijl/routes.mjs:94`). Bij `regels` staat er een zin bij die naar de tools `document_maken` en `mail_opmaken` wijst (`huisstijl/routes.mjs:95`). De bestanden worden bij elk verzoek van schijf gelezen (`huisstijl/routes.mjs:27`, `huisstijl/routes.mjs:92-93`). Op de host van het portaal staat dit pad niet in `PORTAAL_PAD` (`server.mjs:267`).
- **Gegevens:** geen tabel; leest `huisstijl/regels.md`, `huisstijl/merkspec.md` en `huisstijl/bron.json`.
- **Toets:** `huisstijl/toets.mjs:152` (de koppeling: de tool met de vlag uit en aan, de drie delen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/huisstijl'` | `huisstijl/routes.mjs:88` |
| `BLOKKEN` | `huisstijl/routes.mjs:33` |
| `huisstijlLezen` | `urenmcp/mcp.mjs:1031` |
