# Payroll: toetsen

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `payroll/payroll.mjs --toets` | ja (`package.json:18`) | De periode en de jaarwissel (`payroll/payroll.mjs:302-309`); `gmailDag` in het weekend (`payroll/payroll.mjs:310`); `reisSom` met tarief, zonder tarief en privé kosten (`payroll/payroll.mjs:311-318`); de tekst aan het salarisbureau met training en een medewerker zonder uren (`payroll/payroll.mjs:319-326`); de tekst aan de medewerker (`payroll/payroll.mjs:327`); de PDF van de medewerker met escapen en de stand van een bon (`payroll/payroll.mjs:328-334`); geen bestemmingen of projecten in de PDF van het salarisbureau (`payroll/payroll.mjs:335-337`); de ontvangerscontrole met een nep-database (`payroll/payroll.mjs:338-345`); de ronde met de echte sleutelkeuring van `once` en het overslaan van een bestaand voorstel (`payroll/payroll.mjs:346-366`) |
| `payroll/toets-gmail.mjs` | ja (`package.json:18`) | `naarGmail` tegen een toetsdatabase met een nep-`zetInGmail`: de flag na migratie 1541 aan (`payroll/toets-gmail.mjs:15-16`); `voor_regel` blijft liggen (`payroll/toets-gmail.mjs:44-47`); wachten op zondag en voor 09:00, daarna beide voorstellen met de waarschuwing voor alleen de open week in de periode en één keer (`payroll/toets-gmail.mjs:49-64`); alles goedgekeurd geeft geen waarschuwing, een fout wordt vastgelegd en nooit herhaald, `al_in_gmail` (`payroll/toets-gmail.mjs:66-76`); de flag uit (`payroll/toets-gmail.mjs:78-82`) |
| `declaraties/toets.mjs` (deel) | niet nagegaan | `payrollRonde` tegen een toetsdatabase: bonnen tellen niet mee bij het salarisbureau (`declaraties/toets.mjs:161-172`) |

## Wat de toetsen niet dekken, voor zover te zien

- De schooldag (`SCHOOL`): in beide toetsbestanden van de module komt geen notitie met `school` voor.
- `payrollRonde` tegen een echte database met uren, ritten en bonnen in deze module; dat doet alleen het deel in `declaraties/toets.mjs`.
- De uitkomsten `geen_mailbox` en `niemand` van `payrollRonde`.
- De taak `payroll` in `server.mjs` zelf.
- Het meenemen van de PDF in een echt Gmail-concept: `zetInGmail` is in de toets een nep (`payroll/toets-gmail.mjs:1-2`).
- Een zaterdag de 17e in `naarGmail` zelf; `gmailDag` is wel getoetst voor een zaterdag (`payroll/payroll.mjs:310`).
