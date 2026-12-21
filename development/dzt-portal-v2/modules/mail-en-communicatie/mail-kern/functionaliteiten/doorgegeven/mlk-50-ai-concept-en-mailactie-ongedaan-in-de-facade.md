# MLK-50 AI-concept en mailactie ongedaan in de facade

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een AI-concept op een gesprek op verzoek (knop, veeg of Kantoor), met een eigen instructie van hooguit 2000 tekens bij de knop en het ongedaan maken van een mailactie (todo, afsluiting, label, potlood, planblok en andere). De logica staat in `mail/concept-opdracht.mjs` en `mail/notion-todo.mjs` (module mail-weging-en-concepten). Hier alleen wat de facade zelf doet.
- **Stand in v1:** aan voor de routes; het AI-concept op verzoek gaat zonder de vlag `mail.concepten` (`mail/routes.mjs:715`). `[gecontroleerd]` voor de facade.
- **Wie:** wie een grant heeft.
- **Schermen:** Command `#gesprek/<id>`, AI-concept en Ongedaan bij een mailactie (`app.js:4115-4122`, `app.js:4203-4215`); de werklijst (`app.js:5560`, `app.js:5599`, `app.js:5469`, `app.js:5776`); het losse venster, Antwoord met AI (`mailclient/scherm.js:149-167`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/ai-draft` (`mail/routes.mjs:718-735`); `POST /api/v1/threads/:id/actions/undo` (`mail/routes.mjs:737-743`).
- **Regels:** met `achtergrond: true` meteen 202 met de stand; zonder wacht de route op het concept (`mail/routes.mjs:716-717`, `mail/routes.mjs:725-729`). Alleen de veeg zet het concept meteen in Gmail (`mail/routes.mjs:721`, `mail/routes.mjs:724`). De instructie alleen bij de knop, platte tekst, hooguit 2000 tekens (`mail/routes.mjs:722-723`). Uitkomsten: 201 met `draftId`, 409 `al_concept` of `bezig`, 200 `geen`, 404, 429 `budget_op`, anders 503 (`mail/routes.mjs:730-734`). Ongedaan kent alleen de sleutels `todo`, `sales`, `factuur`, `team`, `agenda`, `afwijzing`, `factuurlabel`, `potlood`, `planblok` (`mail/routes.mjs:738`); foutcodes worden statussen (`mail/routes.mjs:741`).
- **Gegevens:** `mail_concept_opdracht`, `mail_drafts`, `mail_actie` (via de logica in de andere module).
- **Toets:** `mail/toets.mjs:1160` (AI-concept op verzoek), `mail/toets.mjs:1220` (mailacties echt).
- **Zekerheid:** `[gecontroleerd]` voor wat in `mail/routes.mjs` staat.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /threads/:id/ai-draft'`, `'POST /threads/:id/actions/undo'` | `mail/routes.mjs:718`, `mail/routes.mjs:737` |
