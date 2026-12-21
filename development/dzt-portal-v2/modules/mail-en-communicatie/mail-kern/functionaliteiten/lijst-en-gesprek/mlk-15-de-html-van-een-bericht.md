# MLK-15 De HTML van een bericht

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de bewaarde HTML van één bericht, voor een weergave in een afgesloten kader.
- **Stand in v1:** aan voor de route (`mail/routes.mjs:532-541`). Buiten `mail/toets.mjs` is in de `.js`-, `.mjs`- en `.html`-bestanden van de repo geen aanroep van dit pad gevonden; het veld `hasHtml` in het gesprek (`mail/routes.mjs:358`) wordt daar ook niet gelezen. `[gecontroleerd]` (zoekopdracht).
- **Wie:** wie een grant heeft; nooit het agent-account (`mail/routes.mjs:534`).
- **Schermen:** geen scherm gevonden.
- **Routes, functie of taak:** `GET /api/v1/threads/:id/html/:berichtId` (`mail/routes.mjs:532-541`).
- **Regels:** beide id's moeten uuid zijn; geen concept of verwijderd bericht (`mail/routes.mjs:535-538`). Opschonen gebeurt volgens het commentaar in de browser met DOMPurify (`mail/routes.mjs:531`); dat woord komt verder nergens in de repo voor. De HTML is bij de sync bewaard tot 524 288 tekens (`mail/gmail/normalize.mjs:117`, `migraties/1355-mail-html.sql:3`).
- **Gegevens:** leest `mail_messages.body_html`.
- **Toets:** `mail/toets.mjs:205-208`.
- **Zekerheid:** `[gecontroleerd]` voor de route; de weergave met DOMPurify is `[alleen documentatie]` (commentaar).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De HTML-route | `mail/routes.mjs:532` |
