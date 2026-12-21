# MLK-17 Gelezen ook in Gmail (achter een vlag)

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** opent de eigenaar een gesprek, dan gaat het label UNREAD in Gmail van de geopende inkomende berichten af. Daarna leest de server per bericht terug.
- **Stand in v1:** achter de flag `mail.gelezen` (false, `migraties/1354-mail-gelezen.sql:4`) en de bundel `archief` (`mail/routes.mjs:402-405`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (het adres in `EIGENAAR`), niet het agent-account, als editor (`mail/routes.mjs:401`, `mail/routes.mjs:404`).
- **Schermen:** geen eigen scherm; volgt op gelezen (MLK-16).
- **Routes, functie of taak:** in `POST /api/v1/threads/:id/read` (`mail/routes.mjs:758`); `gelezenInGmail` (`mail/routes.mjs:400-413`, `mail/gmail/index.mjs:458-473`); `unreadEraf` (`mail/gmail/client.mjs:120-124`).
- **Regels:** alleen inkomende berichten uit het leesbewijs die in DZT nog UNREAD hebben, hooguit 100 (`mail/routes.mjs:406-407`). Alleen het label UNREAD eraf, nooit een ander label (`mail/gmail/client.mjs:119-124`). Een afwijzing 4xx behalve 429 is `mislukt`; al het andere `onbekend`, zonder nieuwe poging (`mail/gmail/index.mjs:465-468`). Wijkt het teruglezen af, dan `onbekend` (`mail/gmail/index.mjs:469`). Pas bij `bevestigd` gaat UNREAD ook in DZT eraf (`mail/gmail/index.mjs:471`). Uitkomsten: `niet_eigenaar`, `uit`, `niet_toegestaan`, `niets`, `bevestigd`, `mislukt`, `onbekend` (`mail/routes.mjs:401-412`).
- **Gegevens:** leest `mail_threads`, `gmail_connections`, `mailbox_grants`, `mail_messages`; schrijft `mail_messages.provider_labels`.
- **Toets:** `mail/toets.mjs:1856-1867`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gelezenInGmail` (route en integratie), `unreadEraf` | `mail/routes.mjs:400`, `mail/gmail/index.mjs:458`, `mail/gmail/client.mjs:120` |
