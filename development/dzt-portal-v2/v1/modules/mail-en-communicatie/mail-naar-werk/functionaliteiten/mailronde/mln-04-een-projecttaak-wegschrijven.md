# MLN-04 Een projecttaak wegschrijven

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke goedgekeurde taak wordt een projecttaak in het project van het gesprek; zonder zeker project komt hij in een vast intern project met het label `project?`.
- **Stand in v1:** alleen met `mail.ronde` aan (`mail/mailronde.mjs:223`); die flag begint uit (`migraties/1405-mail-ronde.sql:16`). In de schaduw komt de taak alleen in `mail_ronde_log.taken`. `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde.
- **Schermen:** de taak verschijnt in het project en onder Uit mail (MLN-05).
- **Routes, functie of taak:** `projectVan` (`mail/mailronde.mjs:142-146`), `externId` (`mail/mailronde.mjs:41`), `schrijfTaak` (`mail/mailronde.mjs:156-173`), de lus in `mailRonde` (`mail/mailronde.mjs:214-227`).
- **Regels:**
  - Het project: de eigen koppeling in `mail_thread_projects`, anders de koppelregel met uitkomst `zeker` die niet ongedaan is; alleen een actief project zonder `afgerond_op` (`mail/mailronde.mjs:142-146`). Anders project 82 (`INTERN`) met het label `project?` (`mail/mailronde.mjs:23`, `mail/mailronde.mjs:219`, `mail/mailronde.mjs:222`).
  - `extern_id` is `gmail-<gesprek>-<laatste bericht>`, met `-a`, `-b` bij meer taken uit één gesprek (`mail/mailronde.mjs:41`, `mail/mailronde.mjs:221`). `extern_bron` is `mail-ronde` (`mail/mailronde.mjs:23`).
  - Tags: `mail-ronde`, het label en eventueel `project?` (`mail/mailronde.mjs:222`). De omschrijving krijgt een bronregel met het onderwerp (hooguit 150 tekens) en de link naar het gesprek in Gmail (`mail/mailronde.mjs:220`, `mail/mailronde.mjs:222`).
  - Elke taak in een eigen transactie; het project wordt vergrendeld en een afgerond project krijgt niets (`mail/mailronde.mjs:157-161`). Het nummer komt uit `volgendNr` (`mail/mailronde.mjs:162`). De taak krijgt `bron = 'hand'`, geen fase (`mail/mailronde.mjs:163-165`).
  - Een bestaande `extern_id` geeft niets door de unieke index (`mail/mailronde.mjs:164`, `migraties/1175-projecttaak-extern.sql:12`).
  - Bij een nieuwe taak: `project.row_version` plus één en audit `mailronde.taak` met project en gesprek (`mail/mailronde.mjs:166-169`).
  - De ronde wijzigt, sluit of heropent geen bestaande taak; er is geen UPDATE op `projectstap` in de ronde (`mail/mailronde.mjs:155-232`).
- **Gegevens:** schrijft `projectstap`, `project`, `audit_event`; leest `mail_thread_projects`, `mail_koppelregel`, `project`.
- **Toets:** `mail/toets-mailronde.mjs:124-138` (aan schrijft met de conventie, project uit de koppelregel of 82 met `project?`, audit, geen tweede keer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectVan`, `schrijfTaak`, `externId` | `mail/mailronde.mjs:142`, `mail/mailronde.mjs:156`, `mail/mailronde.mjs:41` |
| `volgendNr` | `werk/projecttaken.mjs` (import op `mail/mailronde.mjs:20`) |
