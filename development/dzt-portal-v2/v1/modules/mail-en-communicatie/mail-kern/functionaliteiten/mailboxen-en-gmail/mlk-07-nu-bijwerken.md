# MLK-07 Nu bijwerken

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de editor vraagt een sync aan. De server haalt niet zelf op, maar zet de volgende poging op nu; de sync-ronde pakt hem bij de volgende tik.
- **Stand in v1:** aan voor de route (`mail/routes.mjs:626-632`); er gebeurt pas iets als de sync-ronde draait (MLK-09, flag `mail.gmail`). `[gecontroleerd]`.
- **Wie:** `editor` van de mailbox (`mail/routes.mjs:628-629`).
- **Schermen:** Command `#mail/instellingen`, Nu bijwerken (`app.js:4387`); de werklijst, Nu ophalen, die elke verbonden mailbox laat bijwerken en daarna vergelijkt (`app.js:5924-5932`).
- **Routes, functie of taak:** `POST /api/v1/mailboxes/:id/sync` (`mail/routes.mjs:626-632`).
- **Regels:** zonder grant als editor of zonder sync-stand 404 (`mail/routes.mjs:630`). Antwoord 202 `{ queued: true }` (`mail/routes.mjs:631`).
- **Gegevens:** schrijft `gmail_sync_state.next_attempt_at`.
- **Toets:** geen toets gevonden op dit pad.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /mailboxes/:id/sync'`, `nuOphalen` | `mail/routes.mjs:626`, `app.js:5924` |
