# PAY-07 Het voorstel aan het salarisbureau met de totalen

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één mailvoorstel per verloningsmaand aan het salarisbureau met per medewerker de uren en reiskosten, in de tekst en als
  PDF. Zonder klanten, projecten, bestemmingen of notities.
- **Stand in v1:** aan (`payroll/payroll.mjs:203-211`).
- **Wie:** gemaakt door de taak; versturen doet de eigenaar (PAY-10).
- **Schermen:** geen eigen scherm; het voorstel staat in Command (PAY-10).
- **Routes, functie of taak:** `payrollTekst` (`payroll/payroll.mjs:81-92`), `payrollHtml` (`payroll/payroll.mjs:141-149`), de aanroep
  in `payrollRonde` (`payroll/payroll.mjs:205-211`).
- **Regels:**
  - De ontvanger is de vaste constante `PAYROLL` (adres niet overgenomen) (`payroll/payroll.mjs:24`, `payroll/payroll.mjs:209`).
  - Onderwerp "Gewerkte uren en reiskosten <periode> - DZ Technologies"; bijlage "Uren en reiskosten <maand> - DZ Technologies.pdf"
    als verwijzing `{ payroll_maand, naam }` (`payroll/payroll.mjs:209-210`).
  - Per medewerker in de tekst: uit te betalen uren, bij training ook gewerkt en training; zonder uren "geen uren geschreven"; daarna
    "Te vergoeden" met km en km-vergoeding en voorgeschoten reiskosten, of "Geen reiskosten." (`payroll/payroll.mjs:82-89`).
  - De km in tekst en PDF zijn de km met een tarief (`km_hm - zonder_tarief_hm`) (`payroll/payroll.mjs:86`,
    `payroll/payroll.mjs:145`).
  - De PDF heeft per medewerker de kolommen Gewerkt, Training, Uit te betalen, Km, Km-vergoeding, Voorgeschoten en Te vergoeden, met
    een vaste toelichting onderaan (`payroll/payroll.mjs:143-147`).
  - Het commentaar noemt het salarisbureau een derde: daarom alleen totalen (`payroll/payroll.mjs:10-11`, `payroll/payroll.mjs:140`).
- **Gegevens:** schrijft `payroll_maand` (`pdf`, `draft_id`), `mail_drafts`.
- **Toets:** `payroll/payroll.mjs:321-326`, `payroll/payroll.mjs:335-337` (geen bestemmingen of projecten in de PDF).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `payrollTekst`, `payrollHtml` | `payroll/payroll.mjs:81`, `payroll/payroll.mjs:141` |
| `PAYROLL` | `payroll/payroll.mjs:24` |
| Het voorstel aanmaken | `payroll/payroll.mjs:205-211` |
