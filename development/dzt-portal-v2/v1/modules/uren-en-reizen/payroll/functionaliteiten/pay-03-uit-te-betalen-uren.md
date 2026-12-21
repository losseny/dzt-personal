# PAY-03 Uit te betalen uren: training voor de helft, schooldagen niet

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per medewerker telt het systeem de gewerkte minuten in de periode. Uren op een trainingstaak tellen voor de helft. Een
  schooldag telt nergens mee en staat niet in het overzicht.
- **Stand in v1:** aan (`payroll/payroll.mjs:169-172`, `payroll/payroll.mjs:52`).
- **Wie:** de medewerkers uit PAY-02.
- **Schermen:** geen scherm; de uitkomst staat in de teksten en PDF's van PAY-07 en PAY-08.
- **Routes, functie of taak:** de query in `payrollRonde` (`payroll/payroll.mjs:169-172`); de functie `uit` (`payroll/payroll.mjs:52`);
  de lijst per dag (`payroll/payroll.mjs:191-193`).
- **Regels:**
  - Training is een uur op een taak met de naam `Training` of `Training TC1` (`TRAINING`, `payroll/payroll.mjs:27-28`). Het commentaar
    noemt dat training géven op een andere taak heel telt (`payroll/payroll.mjs:27`).
  - Uit te betalen = totaal min de helft van de training (`payroll/payroll.mjs:52`, `payroll/payroll.mjs:80`).
  - Een schooldag is een uur op een trainingstaak met `school` in de notitie, zonder hoofdlettergevoel (`SCHOOL`,
    `payroll/payroll.mjs:29-32`). Zo'n uur telt niet bij gewerkt, niet bij training (`payroll/payroll.mjs:169-170`) en staat niet in
    de lijst per dag (`payroll/payroll.mjs:193`). Het commentaar noemt een eigen taak School als dit te vaak mist
    (`payroll/payroll.mjs:31`).
  - Uren worden getoond als decimale uren met twee cijfers en een komma (`uur`, `payroll/payroll.mjs:50`).
  - Of een week is ingediend of goedgekeurd, telt niet mee in het rekenen: de query leest alle uren van de periode
    (`payroll/payroll.mjs:169-172`). Alleen PAY-13 kijkt naar de weekstand.
- **Gegevens:** leest `uur`, `taak`, `project` (alleen voor de lijst per dag).
- **Toets:** `payroll/payroll.mjs:319-323` (training telt half), `payroll/payroll.mjs:331`. Voor de schooldag is geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRAINING`, `SCHOOL`, `uit`, `uur` | `payroll/payroll.mjs:28`, `payroll/payroll.mjs:32`, `payroll/payroll.mjs:52`, `payroll/payroll.mjs:50` |
| De optelling per medewerker | `payroll/payroll.mjs:169-172` |
| De lijst per dag | `payroll/payroll.mjs:191-193` |
