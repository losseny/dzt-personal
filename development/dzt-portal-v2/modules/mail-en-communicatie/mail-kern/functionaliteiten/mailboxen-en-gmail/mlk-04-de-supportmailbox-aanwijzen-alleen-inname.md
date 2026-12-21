# MLK-04 De supportmailbox aanwijzen (alleen inname)

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een mailbox van soort `support` wordt aangewezen voor Service. De sync haalt zijn mail op, maar schrijft die nooit in de tabellen van DZT Mail: elk bericht gaat naar `support_bericht`, dat alleen Service leest.
- **Stand in v1:** aan voor aanwijzen en ophalen (`mail/routes.mjs:571-582`, `mail/gmail/index.mjs:185-204`). Of er in productie een supportmailbox verbonden is, is `[onbekend]`.
- **Wie:** `mail.beheer` (`mail/routes.mjs:567`). Het scherm toont de knop alleen met `canRegister`, als er al een mailbox is en nog geen supportmailbox (`app.js:4407-4412`).
- **Schermen:** Command `#mail/instellingen`, Supportmailbox aanwijzen (`app.js:4407-4412`); bij de mailbox de tekst "support, alleen inname" (`app.js:4379`, `app.js:4383`).
- **Routes, functie of taak:** `POST /api/v1/mailboxes` met `soort: 'support'` (`mail/routes.mjs:571-582`); de supporttak van `processMessage` (`mail/gmail/index.mjs:185-204`); `supportConcept` en `supportConceptBestaat` voor Service (`mail/gmail/index.mjs:586-600`).
- **Regels:** het adres komt uit `supportMailbox` (de configuratie), nooit uit de body (`mail/routes.mjs:569-573`); de standaard staat hard in de code (`mail/routes.mjs:48`, adres niet overgenomen). Bestaat het adres al als gewone mailbox, dan 409 (`mail/routes.mjs:576`). Wie hem aanwijst, krijgt de grant `editor` (`mail/routes.mjs:577`); audit `mailbox.support_registered` (`mail/routes.mjs:579`). `inname_vanaf` wordt bij het aanwijzen gezet (`mail/routes.mjs:574`, `migraties/1125-support-mailbox.sql:5-7`). Verbinden kan alleen met de bundel `support` (readonly plus compose) en die bundel alleen op deze mailbox (`mail/routes.mjs:598-601`, `mail/gmail/index.mjs:49-50`). Concepten, spam en prullenbak worden niet opgeslagen (`mail/gmail/index.mjs:192`). Het vangnet, de relaties en het eigen adres slaan de supportmailbox over (`mail/werklijst.mjs:119`, `mail/werklijst.mjs:406`); het losse venster en de teller ook (`mailclient/scherm.js:34`, `dzt-schil.js:709`).
- **Gegevens:** schrijft `mailboxes`, `mailbox_grants`, `audit_events`, `support_bericht`, `gmail_quarantine`, `gmail_sync_state`.
- **Toets:** `mail/toets.mjs:3588` (de supportmailbox is alleen inname).
- **Zekerheid:** `[gecontroleerd]` voor aanwijzen en ophalen; wat Service met `support_bericht` doet, hoort bij een andere module.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SUPPORT_MAILBOX`, `'POST /mailboxes'` (support) | `mail/routes.mjs:48`, `mail/routes.mjs:571` |
| De supporttak van `processMessage`, `supportConcept` | `mail/gmail/index.mjs:185`, `mail/gmail/index.mjs:586` |
