# Schil: gegevens

**Module:** [Schil](schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De schil zelf (`dzt-schil.js`, `schilwerker.js`, `dzt-app.css`, `manifest.json`, `iconen/`) heeft geen tabellen: wat hij bewaart staat op het toestel (zie [flags en instellingen](flags-en-instellingen.md) en [offline en toestellen](offline-en-toestellen.md)). De tabellen hieronder zijn van het onderdeel huisstijl.

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `stijl_document` | Eén document in huisstijl per rij: `reeks` (uuid), `versie`, `gemaakt_door`, `klant_id`, `project_id`, `soort`, `lezer`, `taal`, `titel`, `spec` (de blokken als JSON), `html`, `pdf` (bytea), `pdf_sha256`, `paginas`, `controle` (JSON), `groen`, `via_claude`, `gemaakt` | `migraties/1340-mcp-stijl.sql:6-27`; index op maker en moment `migraties/1340-mcp-stijl.sql:28` | geschreven door `huisstijl/routes.mjs:134-137`; gelezen door `huisstijl/routes.mjs:81`, `huisstijl/routes.mjs:115`, `huisstijl/routes.mjs:119`, `huisstijl/routes.mjs:123`, `huisstijl/routes.mjs:145` en `huisstijl/stijl-cli.mjs:12` |
| `feature_flag` | De sleutel `mcp.stijl` | `006-koppelingen-en-flags.sql` (volgens [inventaris/tabellen](../../../inventaris/tabellen/tabellen.md)); de rij in `migraties/1340-mcp-stijl.sql:36-38` | geschreven en gelezen door `huisstijl/stijl-cli.mjs:10-11`; gelezen door `urenmcp/mcp.mjs:131` (module van de MCP) |
| `audit_event` | De actie `stijl.document` | `004-audit-en-idempotentie.sql` (volgens de inventaris) | geschreven via `audit` in `huisstijl/routes.mjs:138` (`hulp.mjs:18-20`) |
| `klant` | Naam en juridische naam voor de keuring; bestaan van de klant | `001-basis.sql` (volgens de inventaris) | gelezen door `huisstijl/routes.mjs:72`, `huisstijl/routes.mjs:74`, `huisstijl/routes.mjs:107` |
| `project` | Bestaan van het project en of het bij de klant hoort | `001-basis.sql` (volgens de inventaris) | gelezen door `huisstijl/routes.mjs:108` |
| `product_prijs` | De namen van leveranciers voor de keuring | `013-producten.sql` (volgens de inventaris) | gelezen door `huisstijl/routes.mjs:75` |
| `gebruiker` | De naam van de maker in de lijst | `001-basis.sql` (volgens de inventaris) | gelezen door `huisstijl/routes.mjs:145-146` |

De regels in de migraties van `klant`, `project`, `product_prijs`, `gebruiker`, `feature_flag` en `audit_event` zijn niet zelf gelezen; de bestandsnaam komt uit de inventaris.

## Eenheden en vaste afspraken

- `stijl_document.versie` is een geheel getal groter dan 0; `reeks` en `versie` zijn samen uniek (`migraties/1340-mcp-stijl.sql:9`, `migraties/1340-mcp-stijl.sql:26`).
- `soort` is `rapport`, `roadmap`, `voorstel`, `technisch` of `notitie`; `lezer` is `intern`, `klant` of `derde`; `taal` is `nl` of `en` (`migraties/1340-mcp-stijl.sql:13-15`).
- `titel` is 1 tot 200 tekens in de tabel (`migraties/1340-mcp-stijl.sql:16`); de keuring staat 3 tot 120 toe (`huisstijl/document.mjs:53`).
- `html` is ten hoogste 4194304 bytes, `pdf` ten hoogste 10485760 bytes (`migraties/1340-mcp-stijl.sql:18-19`).
- `pdf_sha256` is 64 hexadecimale tekens (`migraties/1340-mcp-stijl.sql:20`).
- De dag voor de daglimiet is de dag in de tijdzone Europe/Amsterdam (`huisstijl/routes.mjs:123-124`).
- De datum in een document is `JJJJ-MM-DD` (`huisstijl/document.mjs:41`, `huisstijl/document.mjs:57`).
- De runtime-rol `dzt_uren` heeft op `stijl_document` alleen `SELECT` en `INSERT` (`migraties/1340-mcp-stijl.sql:30-34`).
