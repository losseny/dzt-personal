# RIT-30 Reisbudget, reisuurtarief en opslag zetten

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet per project het reisbudget, het tarief voor reisuren en de opslag op kosten.
- **Stand in v1:** aan; geen flag (`reiskosten.mjs:303-317`).
- **Wie:** alleen de eigenaar (adres en `cc.eigenaar`, niet het agent-account); anders 403 (`reiskosten.mjs:277-279`, `reiskosten.mjs:304`).
- **Schermen:** Werk: de knop Reisbudget zetten of Wijzig in het vak (`werk/scherm.js:3804-3816`); het blok Instellingen in de tab (`werk/scherm.js:3895-3900`, `werk/scherm.js:3947-3960`).
- **Routes, functie of taak:** `PUT /api/projectreiskosten/:id` (`reiskosten.mjs:303`).
- **Regels:**
  - `budget_cent` en `reisuur_cent`: hele centen als tekst tot elf cijfers, of leeg (`reiskosten.mjs:273`, `reiskosten.mjs:306-307`).
  - `opslag_bp`: 0 tot en met 10000 basispunten (0 tot 100 procent), of leeg (`reiskosten.mjs:308`).
  - Alleen de velden die meekomen; zonder veld 400 (`reiskosten.mjs:305-309`).
  - Een onbekend project geeft 404 (`reiskosten.mjs:313`).
  - Audit `project.reiskosten` met de namen van de velden (`reiskosten.mjs:315`).
- **Gegevens:** schrijft `project.reisbudget_cent`, `project.reisuur_cent`, `project.reiskosten_opslag_bp`.
- **Toets:** `reiskosten-toets.mjs:111-119` (alleen de eigenaar, niet een andere admin); `reiskosten-toets.mjs:177-186` (reisuurtarief en opslag).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectreiskosten/:id'`, `centOfLeeg`, `reisInstellingen`, `budgetRegel` | `reiskosten.mjs:303`, `reiskosten.mjs:273`, `werk/scherm.js:3947`, `werk/scherm.js:3804` |
