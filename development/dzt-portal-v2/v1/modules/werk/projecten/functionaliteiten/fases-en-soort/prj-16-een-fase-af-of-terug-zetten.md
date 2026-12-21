# PRJ-16 Een fase af of terug zetten

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een fase afzetten (de klik van het team) of terugzetten naar open. De open taken in de fase blijven staan; hun aantal komt terug voor de melding.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:654`).
- **Wie:** `werk.gebruiken`. Via Claude met `project_bijwerken` (`urenmcp/mcp.mjs:736`).
- **Schermen:** Werk, projectpagina: knop Fase af (uitgeschakeld tot de fases ervoor af zijn) of Terug naar open, met een melding met Ongedaan (`werk/scherm.js:2127-2135`, `werk/scherm.js:2168-2170`).
- **Routes, functie of taak:** `POST /api/projectfases/:id/af` (`werk/projecten.mjs:653-668`).
- **Regels:** `af` is een boolean (`werk/projecten.mjs:655`); `row_version` van de fase moet kloppen en het project is niet afgerond (`werk/projecten.mjs:656`). Af kan alleen als de fases ervoor af zijn; terug alleen zolang geen latere fase af is (`werk/projecten.mjs:658-660`). Het systeem zet nooit zelf een fase af (`werk/projecten.mjs:3-4`). Audit `projectfase.af` of `projectfase.terug` (`werk/projecten.mjs:663`). Het antwoord telt open tickets en open stappen in de fase (`werk/projecten.mjs:665-667`).
- **Gegevens:** schrijft `projectfase` (`af_op`, `af_door`), `project.row_version`, `audit_event`; leest `werkitem`, `projectstap`.
- **Toets:** `werk/toets.mjs:443`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectfases/:id/af'` | `werk/projecten.mjs:653` |
| `zetAf`, `vorigeAf`, `volgendeOpen` | `werk/scherm.js:2127`, `werk/scherm.js:2135` |
