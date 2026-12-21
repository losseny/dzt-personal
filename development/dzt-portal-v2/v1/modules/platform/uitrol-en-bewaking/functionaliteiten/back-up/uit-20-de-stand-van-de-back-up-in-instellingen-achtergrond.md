# UIT-20 De stand van de back-up in Instellingen › Achtergrond

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet onder Bronnen een rij Back-up: `nog geen`, `ok` met de tijd en de uitkomst van Drive, of in rood `mislukt` met de tijd en de foutregel. De taken `backup` en `github` staan in dezelfde tab in de lijst van achtergrondtaken.
- **Stand in v1:** aan.
- **Wie:** alleen de eigenaar (`server.mjs:687`; de tab: `app.js:3132`).
- **Schermen:** Command, Instellingen, tab "AI en automatisering" (`achtergrondTab`, `app.js:3193`, `app.js:3308-3309`).
- **Routes, functie of taak:** `GET /api/achtergrond` (`server.mjs:686-696`), het deel `backup`; de rest van de route (taken, Gmail, hartslag) hoort bij andere modules.
- **Regels:** de route geeft van `backup/laatste.json` alleen `ok`, `tijd`, `drive` en `fout` door (`server.mjs:688-691`). Is er geen bestand, dan `null` (`backup.mjs:63-65`).
- **Gegevens:** geen tabellen voor dit deel; het bestand `backup/laatste.json`.
- **Toets:** geen toets gevonden voor dit deel.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/achtergrond'` | `server.mjs:686` |
| `achtergrondTab`, de rij Back-up | `app.js:3193`, `app.js:3308` |
| `laatsteBackup` | `backup.mjs:63` |
