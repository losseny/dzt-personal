# MLW-15 Een concept maken: nieuw, antwoorden, allen beantwoorden of doorsturen

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker begint een concept in DZT. Bij een antwoord of doorsturen zet de server ontvangers, onderwerp, koppen en citaat uit het bronbericht; de standaardhandtekening van de mailbox komt er als momentopname in. PostgreSQL is de bron, zodat telefoon en laptop hetzelfde concept zien.
- **Stand in v1:** aan (`mail/routes.mjs:831-833`). Op het portaal en voor de eigenaar op `app.` wordt het opstelscherm van Command doorgestuurd naar `/#concepten` (`app.js:119`, `app.js:131`); zie MLW-44. `[gecontroleerd]`.
- **Wie:** een grant met rol `editor` op de mailbox (`mail/concepten.mjs:148-153`, `mail/concepten.mjs:230`, `mail/concepten.mjs:238`); het bronbericht moet in een mailbox staan waarop hij een grant heeft (`mail/concepten.mjs:233-235`). Het agent-account mag `POST /api/v1/drafts` en `GET /api/v1/drafts/:id` (`server.mjs:381`).
- **Schermen:** Command: Beantwoorden, Allen beantwoorden en Doorsturen in een gesprek (`app.js:4113-4114`, `app.js:4441-4444`), Nieuwe mail onder de stapel (`app.js:5034-5037`); het losse venster (`mailclient/scherm.js:202`, module mail-kern); de MCP-tool `concept_maken` (`mcp-tools.mjs:153`).
- **Routes, functie of taak:** `GET /api/v1/drafts` (lijst, `mail/routes.mjs:831`, `mail/concepten.mjs:219-221`); `POST /api/v1/drafts` (`mail/routes.mjs:832`, `mail/concepten.mjs:225-252`); `GET /api/v1/drafts/:id` (`mail/routes.mjs:833`, `mail/concepten.mjs:222`).
- **Regels:** modus `new`, `reply`, `reply_all` of `forward` (`mail/concepten.mjs:227`). Antwoorden: Reply-To, anders From; allen: ook de oorspronkelijke Aan, Cc blijft Cc; een antwoord op een eigen bericht gaat naar diens ontvangers; eigen adressen eruit, ontdubbeld, nooit Bcc (`mail/concepten.mjs:40-57`). Onderwerp met `Re:` of `Fwd:` als dat er nog niet staat (`mail/concepten.mjs:59-63`). In-Reply-To en References uit de RFC-koppen, samen hooguit 998 tekens (`mail/concepten.mjs:65-72`). Het citaat hooguit 20.000 tekens met "[…ingekort]" (`mail/concepten.mjs:76-82`). Doorsturen heeft geen gesprek en geen ontvangers (`mail/concepten.mjs:239-240`, `mail/concepten.mjs:246`). Idempotent met een Idempotency-Key van 16 tot 100 tekens (`mail/concepten.mjs:228`, `mail/domain.mjs:39-50`). Elke aanmaak schrijft een revisie en de audit `draft.created` (`mail/concepten.mjs:248-249`). De lijst: hooguit 200 open concepten, nieuwste eerst (`mail/concepten.mjs:220`).
- **Gegevens:** schrijft `mail_drafts`, `mail_draft_revisions`, `audit_events`, `operations`; leest `mail_messages`, `mail_threads`, `mailbox_grants`, `mailboxes`, `mail_signatures`.
- **Toets:** `mail/toets.mjs:396` (antwoorden met ontvangers uit de bron), `mail/toets.mjs:412` (twee apparaten).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakConcepten`, `maak`, `lijst`, `draftVorm` | `mail/concepten.mjs:163`, `mail/concepten.mjs:225`, `mail/concepten.mjs:219`, `mail/concepten.mjs:139` |
| `antwoordOntvangers`, `onderwerp`, `referenties`, `citaat` | `mail/concepten.mjs:45`, `mail/concepten.mjs:59`, `mail/concepten.mjs:66`, `mail/concepten.mjs:77` |
