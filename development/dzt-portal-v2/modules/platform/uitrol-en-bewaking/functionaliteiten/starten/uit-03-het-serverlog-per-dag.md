# UIT-03 Het serverlog per dag

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alles wat de server naar stdout en stderr schrijft gaat ook naar `logs/server-JJJJ-MM-DD.log`. Het commentaar geeft als reden dat de taak in een verborgen console draait.
- **Stand in v1:** aan, alleen als de server via `herstart.mjs` start. Bij `npm start` (`node server.mjs`, `package.json:11`) loopt dit blok niet.
- **Wie:** geen gebruiker; het proces zelf.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; het blok in `herstart.mjs:44-67`.
- **Regels:**
  - Bij elke start gaan logbestanden ouder dan 14 dagen weg (`herstart.mjs:48-49`).
  - Hooguit 500 MB per dag; daarna één regel "logbestand vol" en verder alleen de console (`herstart.mjs:52`, `herstart.mjs:58-61`).
  - Een schrijffout komt één keer met zijn code op de echte stderr (`herstart.mjs:62`).
  - Een `uncaughtException` wordt gelogd met alleen de code of de soort en de eerste eigen regel uit de stack, niet de melding (`herstart.mjs:65-66`).
  - De map `logs/` staat in `.gitignore` (`.gitignore:9`).
- **Gegevens:** geen tabellen; bestanden in `logs/`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schrijf`, `MAX_LOG`, het omleiden van `process.stdout.write` | `herstart.mjs:52-64` |
| Opruimen na 14 dagen | `herstart.mjs:48-49` |
| `uncaughtExceptionMonitor` | `herstart.mjs:66` |
| De lezer van dit log voor AI-metingen (UIT-37) | `scripts/ai-meting.mjs:22-28` |
