# SRV-28 De stand van de achtergrond bekijken

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet per achtergrondtaak de laatste poging en uitkomst, de laatste back-up, de stand van de Gmail-sync per mailbox en de hartslag van de triage.
- **Stand in v1:** aan.
- **Wie:** alleen de eigenaar, anders 403 (`server.mjs:687`).
- **Schermen:** Command, Instellingen › AI en automatisering (`app.js:3132`, `app.js:3196`).
- **Routes, functie of taak:** `GET /api/achtergrond` (`server.mjs:686-696`).
- **Regels:**
  - `taken`: `achtergrond.lijst()`, of een lege lijst als er geen register is meegegeven (`server.mjs:690`).
  - `backup`: `ok`, `tijd`, `drive` en `fout` van `laatsteBackup()` (`server.mjs:688`, `server.mjs:691`).
  - `gmail`: per mailbox het adres, de status, het laatste succes, de foutcode en het aantal mislukkingen (`server.mjs:692-693`).
  - `hartslag`: alleen met de vlag `cc.triage` aan (`server.mjs:694`).
- **Gegevens:** leest `mailboxes`, `gmail_connections`, `gmail_sync_state`, `feature_flag`.
- **Toets:** `toets.mjs:331-334` (een ander dan de eigenaar krijgt 403; het antwoord heeft `taken`, `gmail`, `backup` en `hartslag`). Het register zelf heeft `achtergrond.mjs --toets`.
- **Zekerheid:** `[gecontroleerd]`. De inhoud van `achtergrond.lijst()`, `laatsteBackup()` en `hartslag()` hoort bij andere modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/achtergrond'` | `server.mjs:686` |
| `achtergrondTab` | `app.js:3193` |
