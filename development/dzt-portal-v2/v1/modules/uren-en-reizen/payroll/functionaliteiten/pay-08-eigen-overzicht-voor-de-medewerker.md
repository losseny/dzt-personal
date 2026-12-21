# PAY-08 Het eigen overzicht voor de medewerker

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per medewerker één mailvoorstel aan hemzelf met een korte tekst en een PDF: zijn uren per dag met project en taak, zijn
  ritten met bestemming en vergoeding en zijn bonnen met de stand.
- **Stand in v1:** aan (`payroll/payroll.mjs:185-201`).
- **Wie:** gemaakt door de taak; versturen doet de eigenaar (PAY-10).
- **Schermen:** geen eigen scherm; het voorstel staat in Command (PAY-10).
- **Routes, functie of taak:** `medewerkerTekst` (`payroll/payroll.mjs:95-99`), `overzichtHtml` (`payroll/payroll.mjs:123-138`), de
  aanroep in `payrollRonde` (`payroll/payroll.mjs:191-200`).
- **Regels:**
  - De ontvanger is het e-mailadres van de medewerker uit `gebruiker` (`payroll/payroll.mjs:172`, `payroll/payroll.mjs:198`).
  - Onderwerp "Je urenoverzicht van <periode>"; bijlage "Urenoverzicht <maand> - <naam>.pdf" als verwijzing `{ overzicht_id, naam }`
    (`payroll/payroll.mjs:198-199`).
  - De tekst begint met de voornaam, noemt de uit te betalen uren, bij training ook gewerkt en training; daarna de reiskosten als die er
    zijn (`payroll/payroll.mjs:96-98`).
  - De PDF heeft vier vakken bovenaan (Gewerkt, Waarvan training, Uit te betalen, Te vergoeden) en drie tabellen: Uren, Ritten en Bonnen
    (`payroll/payroll.mjs:125-136`).
  - In Ritten staan alleen ritten met km of kosten; de Totaal-rij telt alle km, ook die zonder tarief; daaronder een regel over km
    zonder km-tarief (`payroll/payroll.mjs:130-133`, `payroll/payroll.mjs:120`).
  - Een trainingsuur krijgt "(training, telt voor de helft)" (`payroll/payroll.mjs:129`).
- **Gegevens:** schrijft `payroll_overzicht` (`pdf`, `draft_id`), `mail_drafts`; leest `uur`, `project`, `taak`, `rit`, `declaratie`.
- **Toets:** `payroll/payroll.mjs:327-334`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `medewerkerTekst`, `overzichtHtml`, `zonder` | `payroll/payroll.mjs:95`, `payroll/payroll.mjs:123`, `payroll/payroll.mjs:120` |
| Het voorstel aanmaken | `payroll/payroll.mjs:191-200` |
