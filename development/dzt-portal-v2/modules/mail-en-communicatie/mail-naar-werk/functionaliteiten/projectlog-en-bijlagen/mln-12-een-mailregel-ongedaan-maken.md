# MLN-12 Een mailregel of voorstelregel ongedaan maken

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een regel die uit de mail kwam (vanzelf of via Werk project bij) verdwijnt uit beeld; het bericht komt nooit meer terug. Het log blijft alleen toevoegen.
- **Stand in v1:** aan (`mail/projectlog-regel.mjs:68-74`). `[gecontroleerd]`.
- **Wie:** de route hoort bij het projectlog en eist `isBaas` (`werk/projectlog.mjs:65-67`).
- **Schermen:** het projectlog, knop Ongedaan bij een regel met bron `mailregel` of `mailvoorstel` (`werk/scherm.js:2330-2334`).
- **Routes, functie of taak:** `projectlogOngedaan` (`mail/projectlog-regel.mjs:68-74`) in `POST /api/projectlog/:id/ongedaan` (`werk/projectlog.mjs:65-72`).
- **Regels:** alleen een regel van dit project met bron `mailregel` of `mailvoorstel` die nog niet weg is; anders 404 (`mail/projectlog-regel.mjs:69-71`, `werk/projectlog.mjs:69`). De regel krijgt `weg`; de rij in `mail_projectlog` met dat log-id gaat op `ongedaan` (`mail/projectlog-regel.mjs:69`, `mail/projectlog-regel.mjs:72`). Audit `projectlog.ongedaan` in de route (`werk/projectlog.mjs:70`).
- **Gegevens:** schrijft `project_log.weg`, `mail_projectlog`.
- **Toets:** geen eigen toets gevonden in de gelezen koppen.
- **Zekerheid:** `[gecontroleerd]`. Wat `isBaas` precies toelaat is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectlogOngedaan` | `mail/projectlog-regel.mjs:68` |
| `'POST /api/projectlog/:id/ongedaan'` | `werk/projectlog.mjs:65` |
