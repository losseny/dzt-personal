# VND-36 Het werkblok met zijn zaak

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** loopt er nu een werkblok uit DZT Mail, dan toont de code de zaak erachter: de stand van de klant (offerte, deal, tickets) en de laatste mail, met één actie (Open concept of Open gesprek).
- **Stand in v1:** aan (`dag/routes.mjs:424-463`, `vandaag/context.mjs:161-187`).
- **Wie:** alleen de eigenaar (`dag/routes.mjs:434`).
- **Schermen:** het startscherm via `GET /api/dag` (veld `werkblok`, `dag/routes.mjs:1141`); als context voor Chief (`dag/routes.mjs:706-707`, `server.mjs:634`).
- **Routes, functie of taak:** `werkblok` (`dag/routes.mjs:433`), `werkblokUit` (`vandaag/context.mjs:169`), `WERKBLOK_SQL` (`dag/routes.mjs:117`).
- **Regels:**
  - De zaak uit de markering via het dagplan; zonder markering "Geen zaak gekoppeld." (`dag/routes.mjs:437-439`, `vandaag/context.mjs:171`).
  - Het gesprek alleen in de eigen mailboxen; niet gewogen telt als privé (`dag/routes.mjs:112-125`).
  - Privé of een reismail: geen context (`vandaag/context.mjs:173`, `dag/routes.mjs:448-450`).
  - Leest Open met `?stil`, zodat het nooit op een lopende bouw van Open wacht (`dag/routes.mjs:441-442`).
  - Hooguit twee regels en één actie; nooit mailtekst (`vandaag/context.mjs:166-167`, `vandaag/context.mjs:183-186`).
  - Bewaard 2 minuten (`dag/routes.mjs:52`); nooit Google Routes (`dag/routes.mjs:429`).
- **Gegevens:** leest `mail_threads`, `mail_messages`, `mail_weging`, `mailbox_grants`, `app_users`.
- **Toets:** `dag/toets-werkblok.mjs:11`, `dag/toets-werkblok.mjs:37`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkblok`, `WERKBLOK_SQL` | `dag/routes.mjs:433`, `dag/routes.mjs:117` |
| `werkblokUit` | `vandaag/context.mjs:169` |
