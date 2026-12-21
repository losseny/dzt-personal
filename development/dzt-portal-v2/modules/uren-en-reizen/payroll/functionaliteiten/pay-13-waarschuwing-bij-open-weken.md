# PAY-13 Waarschuwing bij een week die niet is goedgekeurd

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zet de server een voorstel vanzelf in Gmail (PAY-12) en heeft een medewerker in de periode een week die niet is
  goedgekeurd, dan komt bovenaan het concept een vaste waarschuwing met naam en week. De eigenaar haalt die zelf weg voor versturen.
- **Stand in v1:** achter de flag `payroll.gmail.auto`, beginwaarde true; alleen in de weg van PAY-12 (`payroll/payroll.mjs:267-268`).
- **Wie:** de server.
- **Schermen:** geen scherm; de tekst staat in het Gmail-concept.
- **Routes, functie of taak:** `openWeken` (`payroll/payroll.mjs:233-240`), `waarschuwing` (`payroll/payroll.mjs:230-231`).
- **Regels:**
  - Voor het voorstel van een medewerker telt alleen die medewerker; voor het voorstel aan het salarisbureau alle actieve medewerkers
    uit `PER_UUR` (`payroll/payroll.mjs:251`, `payroll/payroll.mjs:255-256`).
  - Een week telt als hij uren heeft in de periode of een weekstand die de periode raakt zonder `uur_week` met
    `status = 'goedgekeurd'` (`payroll/payroll.mjs:234-239`).
  - De tekst begint met "LET OP, alleen voor jou (haal dit weg voor je verstuurt)" en wordt vóór `body_text` gezet
    (`payroll/payroll.mjs:230-231`, `payroll/payroll.mjs:268`).
  - Bij een concept dat al in Gmail staat of weg is, komt er geen waarschuwing (`payroll/payroll.mjs:264-266`).
  - Bij het zetten van de waarschuwing wordt `updated_at` bijgewerkt maar niet `revision` (`payroll/payroll.mjs:268`).
- **Gegevens:** leest `uur`, `uur_week`, `gebruiker`; schrijft `mail_drafts.body_text`.
- **Toets:** `payroll/toets-gmail.mjs:51-61` (alleen de open week binnen de periode), `payroll/toets-gmail.mjs:74` (alles goedgekeurd,
  geen waarschuwing).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `openWeken`, `waarschuwing` | `payroll/payroll.mjs:233`, `payroll/payroll.mjs:230` |
| Het zetten in het concept | `payroll/payroll.mjs:267-268` |
