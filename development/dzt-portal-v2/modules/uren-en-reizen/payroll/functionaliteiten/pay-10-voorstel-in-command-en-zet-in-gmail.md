# PAY-10 Het voorstel in Command en Zet in Gmail op eigen klik

**Module:** [Payroll](../payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet de payrollvoorstellen in Command tussen zijn mailvoorstellen, met het label "uren voor payroll". Hij kan ze
  aanpassen, in Gmail zetten of weggooien; versturen doet hij zelf. Bij het zetten in Gmail gaat de PDF mee.
- **Stand in v1:** aan (`app.js:4609`, `app.js:4775`, `mail/naar-gmail.mjs:28-36`).
- **Wie:** de eigenaar van het concept met een editor-recht op de mailbox (`mail/naar-gmail.mjs:78-79`).
- **Schermen:** Command, de mailvoorstellen: de tag "Voorstel, nog niet in Gmail" en de tag "uren voor payroll" (`app.js:4775`,
  `app.js:4609`). Het scherm zelf hoort bij DZT Mail (`mail-weging-en-concepten`).
- **Routes, functie of taak:** de routes van DZT Mail voor voorstellen (niet in deze module); de bijlage via `haalBijlage` in
  `zetInGmail` (`mail/naar-gmail.mjs:90-95`) en bij Pas aan (`mail/stapel.mjs:320-325`), beide met `overzichtPdf` uit deze module
  (`mail/naar-gmail.mjs:11`, `mail/naar-gmail.mjs:34-36`).
- **Regels:**
  - De PDF staat in `payroll_overzicht` of `payroll_maand`; het concept bewaart alleen de verwijzing in `mail_drafts.bijlage`
    (`migraties/1172-payroll-overzicht.sql:2-3`, `migraties/1176-payroll-pdf.sql:2-3`, `mail/concepten.mjs:282`).
  - De PDF gaat alleen mee als de ontvangerscontrole van PAY-11 goed is; anders geeft Zet in Gmail een foutcode
    (`mail/naar-gmail.mjs:35-36`, `mail/naar-gmail.mjs:95`).
  - Een PDF groter dan `BIJLAGE_MAX` geeft `bijlage_te_groot` (`mail/naar-gmail.mjs:23`, `mail/naar-gmail.mjs:45`).
  - Aanpassen, Zet in Gmail en Weg zijn elk een klik; Verstuur bestaat alleen op een concept dat in Gmail staat (`app.js:4605`).
- **Gegevens:** leest `mail_drafts`, `payroll_overzicht`, `payroll_maand`, `gebruiker`.
- **Toets:** geen toets van de klik gevonden in deze module; `mail/toets.mjs` is niet doorzocht op payroll.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen hierboven; de rest van het scherm en de routes van DZT Mail zijn niet gelezen
  `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VOORSTEL_BRON`, de tag | `app.js:4609`, `app.js:4775` |
| `haalBijlage`, `zetInGmail` | `mail/naar-gmail.mjs:32`, `mail/naar-gmail.mjs:72` |
| Pas aan met bijlage | `mail/stapel.mjs:324` |
