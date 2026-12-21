# PAY-14 Uitkomst en log van de taak

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de taak `payroll` geeft een stand terug aan het register van achtergrondtaken en schrijft een regel in het serverlog als er
  iets gebeurde.
- **Stand in v1:** aan (`server.mjs:2033-2040`).
- **Wie:** de server; de stand van de taak is te zien in Instellingen › Achtergrond volgens het commentaar (`server.mjs:1740`).
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** de taak `payroll` (`server.mjs:2033-2040`).
- **Regels:**
  - `payrollRonde` geeft `niets`, `geen_mailbox`, `niemand` of `voorstel` (`payroll/payroll.mjs:163`, `payroll/payroll.mjs:167`,
    `payroll/payroll.mjs:173`, `payroll/payroll.mjs:212`). Alles behalve `niets` gaat als event `payroll` in het log
    (`server.mjs:2035`).
  - `naarGmail` geeft `uit`, `niets`, `wacht` of een object met per voorstel de code; alleen het object gaat als event `payroll_gmail`
    in het log, met ids en codes (`payroll/payroll.mjs:241`, `server.mjs:2036-2038`).
  - De taak geeft de uitkomst van `payrollRonde` terug, niet die van `naarGmail` (`server.mjs:2039`).
  - Gooit `payrollRonde` een fout, dan loopt `naarGmail` in die ronde niet (`server.mjs:2034-2037`).
  - Het register laat nooit twee rondes van dezelfde taak tegelijk lopen (`achtergrond.mjs:147`).
- **Gegevens:** geen eigen; het register bewaart de stand (module Achtergrond en AI).
- **Toets:** geen toets van de taak zelf gevonden.
- **Zekerheid:** `[gecontroleerd]`; hoe het register een fout vastlegt, is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De taak `payroll` | `server.mjs:2033-2040` |
| Het register `elke` | `server.mjs:1740-1743`, `achtergrond.mjs:143-150` |
