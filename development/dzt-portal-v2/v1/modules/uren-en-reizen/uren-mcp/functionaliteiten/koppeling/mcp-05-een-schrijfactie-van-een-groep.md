# MCP-05 Een schrijfactie van een groep: plafond, opdracht_id en audit

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Elke tool van een groep die iets schrijft, loopt door één functie. Die zorgt voor een eigen transactie, de daglimiet per persoon, het optioneel herhaalbaar maken met een `opdracht_id` en een auditregel.
- **Stand in v1:** aan voor elke schrijvende tool van een groep (`urenmcp/mcp.mjs:204-227`).
- **Wie:** de gebruiker van de tool; de limieten zijn per persoon.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `schrijf` (`urenmcp/mcp.mjs:204-227`), `tx` (`urenmcp/mcp.mjs:134-143`), `limietenVan` (`urenmcp/limieten.mjs:13-16`).
- **Regels:** `opdracht_id` moet, als hij is meegegeven, de vorm van een UUID hebben, anders 400 (`urenmcp/mcp.mjs:205`). De transactie zet `dzt.ik` op het id van de gebruiker (`urenmcp/mcp.mjs:138`); een fout draait alles terug (`urenmcp/mcp.mjs:142`). Met `opdracht_id`: een rij in `command_receipt` met een SHA-256 over de actie en de inhoud (`urenmcp/mcp.mjs:207-209`). Bestaat de sleutel al, dan komt het eerste antwoord terug met `al_gedaan: true` als de gebruiker, de hash en het antwoord kloppen; anders 409 (`urenmcp/mcp.mjs:210-214`). Tellen en schrijven gebeuren onder `pg_advisory_xact_lock(1190, ik.id)` (`urenmcp/mcp.mjs:216`). De telling leest `audit_event`: de regels van deze persoon met een actie die begint met `mcp.` sinds het begin van de dag in Europe/Amsterdam (`urenmcp/mcp.mjs:218-219`). Boven `totaal` van de persoon: 429 (`urenmcp/mcp.mjs:220`). Heeft de actie een eigen limiet (`taak_aanmaken`, `taak_bijwerken`, `ticket_maken`, `offerte_opstellen`), dan geldt die ook: 429 (`urenmcp/mcp.mjs:221`, `urenmcp/limieten.mjs:8`). Na de actie: audit `mcp.<actie>` met het type, het id van het object en de details die de tool opgeeft (`urenmcp/mcp.mjs:222-223`). Het antwoord gaat in `command_receipt` (`urenmcp/mcp.mjs:224`). De uren-tools gebruiken deze functie niet: zij tellen acties die met `urenmcp.` beginnen tegen `MAX_PER_DAG = 200` (`urenmcp/mcp.mjs:68`, `urenmcp/mcp.mjs:145-150`). De twee tellingen tellen elkaars regels niet mee (`urenmcp/mcp.mjs:147`, `urenmcp/mcp.mjs:218`).
- **Gegevens:** leest en schrijft `command_receipt`; leest `audit_event` en `mcp_limiet`; schrijft `audit_event`.
- **Toets:** `urenmcp/toets.mjs:584-599` (limieten per persoon); het plafond van de uren in `urenmcp/toets.mjs:175-178`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schrijf` | `urenmcp/mcp.mjs:204` |
| `tx` | `urenmcp/mcp.mjs:134` |
| `binnenPlafond` | `urenmcp/mcp.mjs:145` |
| `limietenVan`, `STANDAARD`, `HARD` | `urenmcp/limieten.mjs:8-16` |
