# MLN-06 Een taak uit mail naar een ander project verplaatsen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een taak van de mailronde in het goede project; het label `project?` verdwijnt.
- **Stand in v1:** aan (`mail/mailronde.mjs:254-269`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, anders 404 (`mail/mailronde.mjs:255`, `mail/mailronde.mjs:239`).
- **Schermen:** Uit mail, de keuzelijst Naar project bij een open taak met `project?` (`werk/scherm.js:1916-1925`, `werk/scherm.js:1932`).
- **Routes, functie of taak:** `POST /api/mailronde/:id/verplaats` met `project_id` en `row_version` (`mail/mailronde.mjs:254-269`).
- **Regels:**
  - `project_id` is een id en `row_version` een geheel getal, anders 400 (`mail/mailronde.mjs:256`).
  - Alleen een taak met `extern_bron = 'mail-ronde'`, anders 404 (`mail/mailronde.mjs:257-258`).
  - Een andere `row_version` geeft 409 (`mail/mailronde.mjs:259`).
  - Het doelproject moet actief zijn zonder `afgerond_op`, anders 409; beide projecten worden vergrendeld (`mail/mailronde.mjs:260-261`).
  - Hetzelfde project: niets gewijzigd (`mail/mailronde.mjs:262`).
  - De taak krijgt het nieuwe project, geen fase, een nieuw nummer achteraan, zonder `project?` en met `row_version` plus één; beide projecten ook (`mail/mailronde.mjs:263-266`).
  - Audit `mailronde.verplaats` met van en naar (`mail/mailronde.mjs:267`).
  - Het scherm toont alleen de keuze bij een open taak met `project?` (`werk/scherm.js:1932`); de route zelf laat elke taak van deze bron verplaatsen.
- **Gegevens:** schrijft `projectstap`, `project`, `audit_event`.
- **Toets:** `mail/toets-mailronde.mjs:140-169` (verplaatsen van een `project?`-taak; regels na 154 niet elk gelezen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/mailronde/:id/verplaats'` | `mail/mailronde.mjs:254` |
| `verplaats` op het scherm | `werk/scherm.js:1916` |
