# PAY-11 De ontvangerscontrole van de PDF-bijlage

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voordat een payroll-PDF mee gaat in een Gmail-concept, kijkt het systeem of alle ontvangers de juiste ontvanger zijn: het
  overzicht van een medewerker alleen naar die medewerker, de totalen alleen naar het salarisbureau. Staat er iemand anders bij, dan gaat
  er geen bijlage mee.
- **Stand in v1:** aan (`payroll/payroll.mjs:279-298`).
- **Wie:** geen gebruiker; DZT Mail roept het aan bij Zet in Gmail en bij Pas aan (`mail/naar-gmail.mjs:34-36`, `mail/stapel.mjs:324`).
- **Schermen:** geen eigen scherm; een fout komt terug als code in het scherm van DZT Mail.
- **Routes, functie of taak:** `overzichtFout` (`payroll/payroll.mjs:283-290`), `overzichtPdf` (`payroll/payroll.mjs:292-298`).
- **Regels:**
  - Voor `{ overzicht_id }` is de enige goede ontvanger het adres van de medewerker van dat overzicht; voor `{ payroll_maand }` het
    adres `PAYROLL`, alleen als die maand een PDF heeft (`payroll/payroll.mjs:284-286`).
  - Alle adressen in aan, cc en bcc tellen mee (`mail/naar-gmail.mjs:30`, `mail/naar-gmail.mjs:94`); vergelijking zonder hoofdletters
    en spaties (`payroll/payroll.mjs:288-289`).
  - Geen ontvangers of een andere ontvanger erbij: `overzicht_andere_ontvanger` (`payroll/payroll.mjs:289`).
  - Geen rij of geen PDF: `bijlage_weg` (`payroll/payroll.mjs:287`, `payroll/payroll.mjs:297`).
  - Het commentaar noemt de reden: het overzicht noemt klanten en bestemmingen (`payroll/payroll.mjs:280-281`).
- **Gegevens:** leest `payroll_overzicht`, `payroll_maand`, `gebruiker`.
- **Toets:** `payroll/payroll.mjs:338-345` (met een nep-database).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overzichtFout`, `overzichtPdf` | `payroll/payroll.mjs:283`, `payroll/payroll.mjs:292` |
| De aanroep in DZT Mail | `mail/naar-gmail.mjs:34-36` |
