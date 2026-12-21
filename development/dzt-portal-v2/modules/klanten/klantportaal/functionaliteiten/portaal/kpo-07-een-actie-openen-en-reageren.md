# KPO-07 Een actie openen en een comment plaatsen

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant opent een actie en ziet de comments die voor de klant zijn; zolang de actie open is, schrijft hij er een comment bij. Het team krijgt een regel in het belletje; de stand blijft van DZT.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** alleen rol `klant` (`klantportaal/routes.mjs:569`).
- **Schermen:** `/mijn#punt/<id>` (`klantportaal/scherm.js:349-358`), formulier `antwoord` (`klantportaal/scherm.js:337-348`).
- **Routes, functie of taak:** `POST /api/mijnreactie` met `punt` (`klantportaal/routes.mjs:566-590`).
- **Regels:** 1 tot 4000 tekens (`klantportaal/routes.mjs:570-571`). Hooguit 30 reacties per account per dag, geteld in de audit onder een advisory lock (`klantportaal/routes.mjs:33`, `klantportaal/routes.mjs:572-575`). Alleen een actie met `bespreek_tekst` van een lopend project van deze klant (`klantportaal/routes.mjs:579-581`); een afgeronde actie of een afgerond project geeft 409 (`klantportaal/routes.mjs:582`). De comment komt in `projectstap_opmerking` met `voor_klant = true` (`klantportaal/routes.mjs:583`). Heeft de actie geen eigenaar, dan meldt de route de projectleider; zonder leider de eigenaar (`klantportaal/routes.mjs:584-587`); met eigenaar meldt de trigger uit migratie 1222 `[alleen documentatie]` (`migraties/1222-mijn-gesprek.sql:8-10`, het commentaar in `klantportaal/routes.mjs:584`). Niet bij alleen offertes (`klantportaal/routes.mjs:568`). Audit `klantportaal.reactie` (`klantportaal/routes.mjs:588`).
- **Gegevens:** schrijft `projectstap_opmerking`, `inbox` (via `inbox_meld`), `audit_event`; leest `projectstap`, `project`, `gebruiker`.
- **Toets:** geen eigen kop gevonden in `klantportaal/toets.mjs` `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de route; de werking van de trigger `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/mijnreactie'` (punt) | `klantportaal/routes.mjs:576` |
| `puntDetail`, `antwoord` | `klantportaal/scherm.js:349`, `klantportaal/scherm.js:337` |
