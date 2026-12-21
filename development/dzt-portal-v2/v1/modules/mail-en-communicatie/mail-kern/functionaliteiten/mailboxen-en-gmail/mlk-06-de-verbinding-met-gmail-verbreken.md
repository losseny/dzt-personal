# MLK-06 De verbinding met Gmail verbreken

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie de mailbox verbond, verbreekt de verbinding. De server trekt het refresh-token in bij Google en wist het. Opgehaalde mail, planning en taken blijven staan.
- **Stand in v1:** achter de flag `mail.gmail` (false): `revoke` roept eerst `enabled` aan (`mail/gmail/index.mjs:108`). `[gecontroleerd]`.
- **Wie:** alleen wie de verbinding maakte, als editor (`mail/gmail/index.mjs:109`, `mail/gmail/index.mjs:25`).
- **Schermen:** Command `#mail/instellingen`, knop Verbreken met bevestiging (`app.js:4388-4389`).
- **Routes, functie of taak:** `POST /api/v1/mailboxes/:id/disconnect` (`mail/routes.mjs:633`); `revoke` (`mail/gmail/index.mjs:107-129`); `client.revoke` (`mail/gmail/client.mjs:93-94`).
- **Regels:** eerst `revoke_pending` met generatie plus één, de lease weg en open OAuth-states verbruikt, met audit `gmail.disconnect_requested` (`mail/gmail/index.mjs:111-114`). Een token dat al ongeldig is, telt als verbroken (`mail/gmail/index.mjs:120`). Daarna `revoked` en het token leeg, alleen als de generatie nog gelijk is; anders `gmail_connection_changed` (`mail/gmail/index.mjs:123-125`). Audit `gmail.disconnected` (`mail/gmail/index.mjs:126`). Zonder verbinding `not_connected` (`mail/gmail/index.mjs:117`).
- **Gegevens:** schrijft `gmail_connections`, `gmail_sync_state`, `gmail_oauth_states`, `audit_events`.
- **Toets:** `mail/toets.mjs:227`, `mail/toets.mjs:375`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /mailboxes/:id/disconnect'`, `revoke` | `mail/routes.mjs:633`, `mail/gmail/index.mjs:107` |
