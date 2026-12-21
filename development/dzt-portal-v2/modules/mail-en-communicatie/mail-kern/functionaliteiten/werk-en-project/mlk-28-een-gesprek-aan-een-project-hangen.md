# MLK-28 Een gesprek aan een project hangen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker hangt een gesprek aan één actief project of haalt het eraf. Zijn keuze wint van de koppelregel; na ontkoppelen komt de regel er niet meer aan.
- **Stand in v1:** aan (`mail/routes.mjs:752`). `[gecontroleerd]`.
- **Wie:** `editor` van de mailbox (`mail/werk.mjs:95`, `mail/werk.mjs:27-34`). Het geeft geen recht op de mail of het project (`mail/werk.mjs:7-8`).
- **Schermen:** Command `#gesprek/<id>`, keuzelijst Project (`app.js:4144-4149`, `app.js:4223`); het losse venster, het vak Project met Koppel, Ontkoppel, Ander project en de kandidaten van de koppelregel (`mailclient/scherm.js:104-133`). Via Claude: MLK-32.
- **Routes, functie of taak:** `POST /api/v1/threads/:id/project` met `{ projectId }` (`mail/routes.mjs:752`); `koppelProject` (`mail/werk.mjs:92-108`).
- **Regels:** `projectId` is een id of `null` (`mail/werk.mjs:93`). Het project moet actief zijn, anders 404 (`mail/werk.mjs:99`). Eén project per gesprek; de bron wordt `mens` (`mail/werk.mjs:100-101`). Daarna `naZijnKeuze` van de koppelregel (`mail/werk.mjs:103`). Audit `mail.project_gekoppeld` of `mail.project_ontkoppeld` (`mail/werk.mjs:104`). Idempotent per sleutel (`mail/werk.mjs:96`).
- **Gegevens:** schrijft `mail_thread_projects`, `operations`, `audit_event`; leest `project`.
- **Toets:** `mail/toets.mjs:466` (fase 6: uren, project en Linear).
- **Zekerheid:** `[gecontroleerd]`. `naZijnKeuze` staat in `mail/koppelregel.mjs` (module mail-naar-werk) en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelProject`, `'POST /threads/:id/project'` | `mail/werk.mjs:92`, `mail/routes.mjs:752` |
| `koppelBlok` (venster) | `mailclient/scherm.js:104` |
