# SVC-23 Terugkerende tickets beheren

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** sjablonen van tickets die op een vast ritme terugkomen: titel, omschrijving, klant, optioneel een Care-contract, eigenaar, prioriteit, ritme (week, maand, kwartaal) en dag. Stoppen en hervatten; nooit wissen.
- **Stand in v1:** lezen achter `werk`; schrijven ook achter `werk.schrijver` (`werk/routes.mjs:749`, `werk/routes.mjs:757`). `[gecontroleerd]`.
- **Wie:** `werk.beheren` naast de gewone toegang tot Werk (flag `werk` aan, geen agent, `werk.gebruiken`), anders 404 (`werk/routes.mjs:738`, `werk/routes.mjs:116-119`); wijzigen vraagt daarnaast `schrijven` (`werk/routes.mjs:749`, `werk/routes.mjs:757`).
- **Schermen:** Beheer, blok Terugkerende tickets (`werk/scherm.js:4902-4945`).
- **Routes, functie of taak:** `GET /api/werkterugkerend` (`werk/routes.mjs:737-747`), `POST /api/werkterugkerend` (`werk/routes.mjs:748-755`), `PUT /api/werkterugkerend/:id` (`werk/routes.mjs:756-767`).
- **Regels:** `keurSjabloon`: titel 1 tot 500, klant moet bestaan, een contract van dezelfde klant, eigenaar uit `TEAM`, prioriteit 0 tot 4, dag 1 tot 7 bij week en 1 tot 28 bij maand en kwartaal (`werk/routes.mjs:149-161`; ook als CHECK in `migraties/1122-werk-terugkerend.sql:22-23`). Wijzigen met `row_version` (`werk/routes.mjs:760`). Van een Care-contract alleen id, klant en omschrijving, nooit een bedrag (`werk/routes.mjs:735`, `werk/routes.mjs:744`). De lijst toont de stand (aan, schaduw, uit), de volgende vervaldag en wanneer laatst een ticket kwam (`werk/routes.mjs:742`, `werk/routes.mjs:745-746`). Audit `werkterugkerend.nieuw` en `werkterugkerend.gewijzigd`.
- **Gegevens:** schrijft `werk_terugkerend`; leest `care_contract`, `klant`, `gebruiker`, `werkitem`.
- **Toets:** `werk/toets-b.mjs` (terugkerende tickets).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurSjabloon`, `SJABLOON` | `werk/routes.mjs:149`, `werk/routes.mjs:42` |
| `volgendeVervaldag`, `periodeVan` | `werk/kern.mjs:453`, `werk/kern.mjs:438` |
| `terugkerendBlok` | `werk/scherm.js:4902` |
