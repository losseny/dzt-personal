# SVC-20 Labels beheren

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van labels lezen, toevoegen, hernoemen en archiveren. Nooit verwijderen: een gearchiveerd label blijft op de tickets staan.
- **Stand in v1:** lezen achter `werk`; beheren ook achter `werk.schrijver` (`werk/routes.mjs:651`, `werk/routes.mjs:660`). `[gecontroleerd]`.
- **Wie:** lezen iedereen met toegang; beheren `werk.beheren`, anders 404.
- **Schermen:** Beheer, blok Labels (`werk/scherm.js:4877-4895`); de keuze bij Aanpassen en bij de bulk (`werk/scherm.js:1534`, `werk/scherm.js:613`).
- **Routes, functie of taak:** `GET /api/werklabels` (`werk/routes.mjs:644-649`), `POST /api/werklabels` (`werk/routes.mjs:650-658`), `PUT /api/werklabels/:id` (`werk/routes.mjs:659-678`).
- **Regels:** naam 1 tot 60 tekens; een naam die al bestaat (ook gearchiveerd, zonder op hoofdletters te letten) geeft 409 (`werk/routes.mjs:652-654`, `werk/routes.mjs:668`). Wijzigen met `row_version` (`werk/routes.mjs:663`). Hernoemen zet de nieuwe naam op elk ticket met dat label, met `row_version + 1` en een auditregel `werkitem.label` per ticket (`werk/routes.mjs:667-673`). Archiveren zet een tijdstip; terugzetten wist het (`werk/routes.mjs:674-675`). De lijst toont per label het aantal tickets (`werk/routes.mjs:647`). De database geeft geen DELETE (`migraties/1120-werk-labels.sql:22-26`). Zaad: 14 labels (`migraties/1120-werk-labels.sql:15-16`), plus 3 voor het Dev-bord (`migraties/1370-dev-bord.sql:10-11`).
- **Gegevens:** schrijft `werklabel`, `werkitem` (`labels`), `audit_event`.
- **Toets:** `werk/toets-b.mjs` (labels).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de drie routes | `werk/routes.mjs:644`, `werk/routes.mjs:650`, `werk/routes.mjs:659` |
| `LABELS` (vertaling uit Linear) | `werk/kern.mjs:50` |
| `beheerScherm` | `werk/scherm.js:4877` |
