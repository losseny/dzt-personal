# UIT-09 Bijwerken na migraties of rollen

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `npm run bijwerken` draait `setup.mjs` (UIT-06), de uitrol-controle (UIT-07), een back-up op verzoek (UIT-13) en de herstart via de taak (UIT-08), in die volgorde.
- **Stand in v1:** aan.
- **Wie:** wie het wachtwoord van de PostgreSQL-superuser kent en in de productiemap staat (via UIT-06).
- **Schermen:** geen scherm; `npm run bijwerken` (`package.json:8`).
- **Routes, functie of taak:** geen route; de keten in `package.json:8`.
- **Regels:** de stappen zijn met `&&` geketend; een fout in een stap stopt de rest (`package.json:8`). Wanneer `bijwerken` in plaats van `uitrollen` hoort, staat in het handboek als "nakijken" (`docs/handboek/uitrollen.md:195`) `[alleen documentatie]`.
- **Gegevens:** zie UIT-06 en UIT-13.
- **Toets:** geen toets gevonden voor de keten als geheel.
- **Zekerheid:** `[gecontroleerd]` voor de volgorde.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De keten van `npm run bijwerken` | `package.json:8` |
