# MLN-30 Een mailactie ongedaan maken

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op zijn klik draait het systeem een uitgevoerde mailactie terug: een todo naar `Archived`, een potlood of werkblok uit de agenda, het label van de berichten, een afsluitconcept weg. Alleen als het nog staat zoals het systeem het maakte.
- **Stand in v1:** aan (`mail/notion-todo.mjs:356-420`). `[gecontroleerd]`.
- **Wie:** een editor van de mailbox van het gesprek (`mail/notion-todo.mjs:357-359`).
- **Schermen:** de werklijst, Haal weg en Ongedaan (route en scherm in mail-kern; `app.js:5769`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/actions/undo` met een vaste sleutel (`mail/routes.mjs:737-743`); `POST /api/v1/werkitems/:id/ongedaan` via `werkitemOngedaan` (`mail/routes.mjs:689`, `mail/werklijst.mjs:19`); `maakOngedaan` (`mail/notion-todo.mjs:356-420`).
- **Regels:**
  - Een potlood dat nog op toestemming wacht: `ongedaan`, tenzij al gevraagd (`bezig`) (`mail/notion-todo.mjs:361-364`).
  - Een werkblok dat op herkansing wacht: uit de agenda als het er staat zoals gezet, dan `ongedaan` (`mail/notion-todo.mjs:367-374`).
  - Alleen een actie op `gedaan` van soort `todo`, `afsluiting`, `label`, `potlood` of `planblok` met een doel; anders `niet_ongedaan_te_maken` (`mail/notion-todo.mjs:375`).
  - Potlood of werkblok: weg zolang het item onveranderd is; zelf aangepast: code `al_aangepast` op de rij (`mail/notion-todo.mjs:376-385`).
  - Label: het label eraf en teruglezen; niet bevestigd: `gmail_weigerde` of `gmail_onzeker` (`mail/notion-todo.mjs:387-397`).
  - Afsluitconcept: alleen als het concept sinds het maken niet is aangepast; in Gmail gooit het systeem niets weg (`gmailZelf`) (`mail/notion-todo.mjs:399-407`).
  - Todo: alleen als Notes het actie-id bevat, Status `Inbox`, dezelfde Name en Priority; niet bewerkt na het teruglezen (een minuut speling); dan `Archived` en teruglezen (`mail/notion-todo.mjs:409-419`).
  - De route vertaalt de fout naar 404, 409 of 503 (`mail/routes.mjs:741`).
- **Gegevens:** schrijft `mail_actie`; leest `mail_actie`, `mail_threads`, `mailbox_grants`, `app_users`, `mail_messages`, `mail_drafts`.
- **Toets:** `mail/toets.mjs:2492`, `mail/toets.mjs:2514`, `mail/toets.mjs:2564` (werkblok); todo en label in de blokken van MLN-25 en MLN-27.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakOngedaan` | `mail/notion-todo.mjs:356` |
| `'POST /threads/:id/actions/undo'` | `mail/routes.mjs:737` |
