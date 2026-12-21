# PRJ-43 Het projectlog lezen en een regel toevoegen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het interne logboek van een project: regels van de soort update, besluit, risico, klantcontact, mail, intern, extra werk (meerwerk) of gebeurtenis, optioneel gekoppeld aan een taak, ticket, document of Gmail-concept. Alleen toevoegen; de tekst van een regel wijzigt nooit.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectlog.mjs:21`).
- **Wie:** `werk.gebruiken`, geen agent (`werk/projectlog.mjs:20-23`). Via Claude met de tool `project_notitie` (`urenmcp/mcp.mjs:740-747`, met `viaClaude`). Regels met `alleen_eigenaar` ziet alleen de eigenaar (`werk/projectlog.mjs:18-19`, `werk/projectlog.mjs:32`).
- **Schermen:** Werk, projectpagina, kaart Logboek en extra werk: een keuze soort (zonder Mail), een tekstveld en de laatste regels met datum, soort, wie en "via Claude" (`logKaart`, `werk/scherm.js:2310-2335`). De pagina krijgt de laatste 60 regels mee (`werk/projecten.mjs:402-404`).
- **Routes, functie of taak:** `GET /api/projectlog/:id` (met `?soort=`) (`werk/projectlog.mjs:26-34`); `POST /api/projectlog/:id` (`werk/projectlog.mjs:36-63`).
- **Regels:**
  - Lezen: hooguit 200 regels, nieuwste eerst, zonder regels die weg zijn; filter op een bekende soort (`werk/projectlog.mjs:28-33`).
  - Toevoegen: soort uit `LOG_SOORTEN` (`werk/projectlog.mjs:12`, `werk/projectlog.mjs:38`); tekst 1 tot 20000 tekens (`werk/projectlog.mjs:40`); datum JJJJ-MM-DD of vandaag in Nederlandse tijd (`werk/projectlog.mjs:15`, `werk/projectlog.mjs:41`); bron 2 tot 40 tekens, standaard `hand` (`werk/projectlog.mjs:42-43`); een Gmail-concept of -gesprek alleen bij soort mail (`werk/projectlog.mjs:45-46`).
  - Een taak, ticket of document moet bij dit project horen; een ticket zonder project mag als het van dezelfde klant is (`werk/projectlog.mjs:47-50`).
  - Idempotent op bron en `extern_id`: de tweede keer komt dezelfde regel terug met `bestond` en een `extern_id` van een ander project geeft 409 (`werk/projectlog.mjs:51-55`, `migraties/1192-projectlog.sql:25`).
  - `in_rapport` standaard aan voor meerwerk en gebeurtenis (`werk/projectlog.mjs:13`, `werk/projectlog.mjs:56-57`).
  - Audit `projectlog.nieuw` met `via_claude` en bron (`werk/projectlog.mjs:61`).
- **Gegevens:** leest `project`, `projectstap`, `werkitem`, `documenten`; schrijft `project_log`, `audit_event`.
- **Toets:** `documenten/toets.mjs:95-99`; `oplevering/toets.mjs:160-161`; `urenmcp/toets.mjs:541`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakProjectlogRoutes`, `LOG_SOORTEN`, `RAPPORT_SOORTEN` | `werk/projectlog.mjs:17`, `werk/projectlog.mjs:12`, `werk/projectlog.mjs:13` |
| `logKaart`, `LOG_SOORT` | `werk/scherm.js:2310`, `werk/scherm.js:2300` |
