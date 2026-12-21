# Bedrijf: regels en grenzen

**Module:** [Bedrijf](bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Alleen lezen in de app.** De route schrijft niets (`bedrijf/bedrijf.mjs:91-97`) en de databaserol van de app mag op `bedrijf_gegeven` alleen `SELECT` (`migraties/1250-bedrijfsgegevens.sql:18-22`). Getoetst: invoegen en wissen geven `permission denied` (`bedrijf/toets.mjs:71-72`).
- **Eén bron per gegeven.** Wat Beheer heeft (onder meer KvK en IBAN), komt nooit uit het archief (`bedrijf/bedrijf.mjs:3`, `bedrijf/bedrijf.mjs:26-27`). Getoetst: geen IBAN of KvK in de rijen uit het archief (`bedrijf/toets.mjs:33`).
- **Elk gegeven heeft een bron.** Archiefrijen dragen titel, id en datum van de pagina (`bedrijf/bedrijf.mjs:31`); Beheer-rijen `BEHEER` (`bedrijf/bedrijf.mjs:80`). Getoetst op `bedrijf/toets.mjs:32` en `bedrijf/toets.mjs:87`.
- **Geen marge.** De margekolom van Vendors gaat niet mee (`bedrijf/bedrijf.mjs:27`, `bedrijf/toets.mjs:33`).
- **Niets terug naar Notion** (`bedrijf/bedrijf.mjs:5`): de module schrijft alleen in `bedrijf_gegeven` (`bedrijf/bedrijf.mjs:70-71`).
- **Slot:** alleen de eigenaar, geen agent; ieder ander 404 `onbekend` (`bedrijf/bedrijf.mjs:92`). Op het portaal opengezet in `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:301`).
- **Import vervangt in één transactie**, of slaat over als er niets is gevonden (`bedrijf/bedrijf.mjs:65-74`). Idempotent in de zin dat opnieuw draaien niet verdubbelt (`bedrijf/toets.mjs:63-64`).
- **Uniek op rubriek en label** (`migraties/1250-bedrijfsgegevens.sql:15`).
- **Audit:** de module schrijft geen audit, niet bij lezen en niet bij de import (`bedrijf/bedrijf.mjs:58-97`).
- **Geen AI** (`bedrijf/bedrijf.mjs:2`).
