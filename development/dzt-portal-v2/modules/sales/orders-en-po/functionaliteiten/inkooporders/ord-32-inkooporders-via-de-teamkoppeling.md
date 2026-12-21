# ORD-32 Inkooporders via de teamkoppeling

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega laat Claude een PO maken (`po_maken`) of de PO's van een project lezen (`po_lezen`) via de teamkoppeling.
- **Stand in v1:** aan in de teamkoppeling (`urenmcp/mcp.mjs:1216-1229`); de onderliggende routes staan achter de flag `werk` (ORD-27). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, niet de rol stagiair; de tool controleert ook de groep `werk` (`urenmcp/mcp.mjs:890-892`, `urenmcp/mcp.mjs:904-905`). De route keurt daarna als ORD-27.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `poMaken` roept intern `GET /api/inkoopordertaak/:id` en `POST /api/inkoopordertaak/:id` aan (`urenmcp/mcp.mjs:890-901`); `poLezen` roept `GET /api/inkooporders/:id` aan (`urenmcp/mcp.mjs:903-910`).
- **Regels:**
  - `po_maken` neemt leverancier en regels uit de taak; zijn de artikelen of aantallen niet compleet, dan 400 met de verwijzing naar de knop PO maken in het portaal (`urenmcp/mcp.mjs:894-897`).
  - Afleveradres weglaten is het kantoor; een eigen afleveradres 5 tot 500 tekens (`urenmcp/mcp.mjs:1217-1223`).
  - `po_maken` loopt via `schrijf` met een `opdracht_id`; het antwoord zegt dat de collega de PDF zelf mailt en dat intrekken in het portaal kan (`urenmcp/mcp.mjs:898-901`).
  - Intrekken heeft geen tool (`urenmcp/mcp.mjs:1216-1229`).
- **Gegevens:** via de routes.
- **Toets:** `inkooporder/toets.mjs:1-2` noemt de MCP in de kop; welke regels het blok precies toetst is niet nagelopen.
- **Zekerheid:** `[gecontroleerd]` voor de tools; `schrijf`, `vind` en `projectVan` in `urenmcp/mcp.mjs` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poMaken`, `poLezen`, de tools | `urenmcp/mcp.mjs:890`, `urenmcp/mcp.mjs:903`, `urenmcp/mcp.mjs:1216`, `urenmcp/mcp.mjs:1226` |
