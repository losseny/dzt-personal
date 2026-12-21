# Uren-MCP: toetsen

**Module:** [Uren-MCP](uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `urenmcp/toets.mjs` (777 regels) | Ja: `toets:keten` in `package.json:18`; los als `toets:urenmcp` (`package.json:159`) | Het adres en de aanmelding (61-77); de instructie en de vijf uren-tools (79-82); de vlag (84-87, 180-182); schrijven, lezen en wijzigen van uren (89-137); `reis_schrijven` (139-173); het plafond per dag (175-178); de groepen en hun lijst van tools per rol (184-200); werk (202-287); projecten en projecttaken (289-361); kennis (363-422); offerte (424-526); documenten (528-539); project en projectlog (541-562); documentatie (564-582); de limieten per persoon (584-599); de migratie 1190 heen en terug (600-609); klanten, zoeken, notities en portaal (611-726); factuur (728-760); vlaggen uit (762-772) |
| `urenmcp/toets-kenniszoek.mjs` (98 regels) | Ja: `toets:keten` in `package.json:18`; los als `toets:kenniszoek` (`package.json:46`) | Woorden (19), wat eerder misging (25), rangorde (36), de vorm van het antwoord (46), niet te ruim (53), suggesties (61), wat aandacht vraagt (71), snelheid bij 600 artikelen (91) |
| `huisstijl/toets.mjs` (deel, module Schil) | `[onbekend]` (niet nagekeken) | De drie stijl-tools via de koppeling (198-256) |
| `vandaag/toets.mjs` (deel, module Vandaag en dag) | `[onbekend]` (niet nagekeken) | `werkDashboard` zelf (214), niet de tool via de koppeling |

De regelnummers in de derde kolom zijn de kopregels van de blokken in het toetsbestand. Van `urenmcp/toets.mjs` zijn de blokken niet regel voor regel gelezen.

De toets draait tegen een toetsdatabase met namaak voor de aanmelding (`urenmcp/toets.mjs:8-12`, `urenmcp/toets.mjs:32`). In `urenmcp/toets.mjs:20` staan e-mailadressen en voornamen hard (niet overgenomen).

## Wat de toetsen niet dekken, voor zover te zien

- `dashboard_lezen` wordt niet aangeroepen; de naam staat alleen in de verwachte lijst van `tools/list` (`urenmcp/toets.mjs:193`).
- `po_maken` en `po_lezen` worden niet aangeroepen; alleen de naam in dezelfde lijst (`urenmcp/toets.mjs:193`).
- De grens van 120 verzoeken per tien minuten heeft geen eigen bewering; een commentaar noemt dat de toets er dicht tegenaan zit (`urenmcp/toets.mjs:564`).
- De grens van 1.048.576 bytes (413) en ongeldige JSON (400) zijn niet gevonden bij het zoeken op de kopregels `[onbekend]`.
- Het blok in Beheer (`claudeLimieten` in `app.js`) heeft geen toets in `urenmcp/`.
- De toets zet de vlaggen rechtstreeks in de database (`urenmcp/toets.mjs:86`, `urenmcp/toets.mjs:185`); hoe een vlag in productie wordt gezet, is hier niet getoetst.
