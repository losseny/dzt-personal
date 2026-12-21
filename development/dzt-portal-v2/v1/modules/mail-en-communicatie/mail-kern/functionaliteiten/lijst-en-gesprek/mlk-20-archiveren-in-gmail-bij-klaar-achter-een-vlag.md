# MLK-20 Archiveren in Gmail bij Klaar (achter een vlag)

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij Klaar haalt de server het label INBOX in Gmail van de berichten tot de versie die de gebruiker zag; bij Heropen zet hij precies de berichten van de laatste bevestigde archivering terug. Daarna leest hij per bericht terug.
- **Stand in v1:** achter de flag `mail.archief` (false, `migraties/115-mail-archiveren.sql:19`) en de bundel `archief` (`mail/routes.mjs:428-431`, `mail/gmail/index.mjs:438`). `[gecontroleerd]`.
- **Wie:** `editor` met een verbonden mailbox (`mail/routes.mjs:429-430`).
- **Schermen:** geen eigen knop; de toast na Klaar of Heropen meldt de uitkomst (`app.js:3395-3402`). De toestemming staat in de instellingen (MLK-11).
- **Routes, functie of taak:** in `POST /api/v1/threads/:id/done` (`mail/routes.mjs:746`); `archiveer` (`mail/routes.mjs:427-452`); `wijzigInbox` (`mail/gmail/index.mjs:434-453`); `inboxLabel` (`mail/gmail/client.mjs:114-118`).
- **Regels:** zonder `expectedContentVersion` `geen_versie` (`mail/routes.mjs:434`). Uitgaande berichten en inkomende tot die versie met het label INBOX (`mail/routes.mjs:435-436`). Hooguit 100 per keer; meer geeft `partial` en de rest blijft in de Inbox (`mail/routes.mjs:437-438`). Elke opdracht wordt vastgelegd met stand `bezig` en daarna de uitkomst (`mail/routes.mjs:444-450`). Alleen het label INBOX, alleen op bericht-id's, geen gesprek in zijn geheel (`mail/gmail/client.mjs:113-118`). Een afwijzing 4xx behalve 429 is `mislukt`; al het andere en een afwijkend teruglezen is `onbekend`, zonder nieuwe poging (`mail/gmail/index.mjs:441-448`). Bij `bevestigd` volgen de labels in DZT meteen (`mail/gmail/index.mjs:450-451`).
- **Gegevens:** schrijft `mail_archief_ops`, `mail_messages.provider_labels`; leest `mail_threads`, `gmail_connections`, `mailbox_grants`.
- **Toets:** `mail/toets.mjs:1807` (archiveren in Gmail).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `archiveer`, `wijzigInbox`, `inboxLabel` | `mail/routes.mjs:427`, `mail/gmail/index.mjs:434`, `mail/gmail/client.mjs:114` |
