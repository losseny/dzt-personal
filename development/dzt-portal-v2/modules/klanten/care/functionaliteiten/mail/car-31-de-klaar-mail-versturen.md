# CAR-31 De klaar-mail versturen

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na goedkeuren stuurt de eigenaar met de knop Verstuur één vaste mail aan het contactadres van het contract: het rapport staat klaar in My DZT. Het rapport zelf gaat niet mee.
- **Stand in v1:** achter de flag `care.mail`, beginwaarde false (`migraties/1310-care-maand-en-mail.sql:39-41`); uit = de mail wordt als `schaduw` vastgelegd en er gaat niets weg (`care/rapport.mjs:484`). `[gecontroleerd]`; de stand in productie is `[onbekend]`.
- **Wie:** alleen de eigenaar; voor ieder ander 404 (`care/rapport.mjs:523`).
- **Schermen:** `/carerapport#<id>`, knop Verstuur bij een goedgekeurd rapport met contactadres, zolang er geen mail weg of onderweg is (`care/rapport-scherm.js:156-158`); daarboven de stand van de laatste mail (`care/rapport-scherm.js:116-118`).
- **Routes, functie of taak:** `POST /api/carerapporten/:id/verstuur` (`care/rapport.mjs:522`); `careMail` (`care/rapport.mjs:472-495`); `rapportMail` (`care/rapport.mjs:154`); de relay `klantRelay` (`server.mjs:1760-1764`, `server.mjs:966`).
- **Regels:** alleen bij stand `goedgekeurd` (409) en met een contactadres (400) (`care/rapport.mjs:525-526`). `careMail` schrijft eerst een rij in `care_mail` in de transactie van de knop; een tweede die weg is of onderweg botst op de unieke index en geeft 409 (`care/rapport.mjs:474-475`, `migraties/1310-care-maand-en-mail.sql:33-34`). Audit `care.mail_rapport` (`care/rapport.mjs:476`). Na de commit, buiten het verzoek: tot 120 keer per 500 ms wachten tot de rij zichtbaar is; dan de flag, het adres opnieuw uit het contract, de relay; de stand wordt `schaduw`, `mislukt` (geen adres, geen relay), `geaccepteerd` of `onbekend` met een reden van hooguit 120 tekens (`care/rapport.mjs:478-492`). De relay leest het geheim `smtp-relay` pas bij het versturen; zonder geldig geheim `mislukt` (`server.mjs:1761-1763`). De mail: vaste tekst in de vorm van het contract met de voornaam van het contact (of de klantnaam) en de naam van de periode (`care/rapport.mjs:104-154`). In `care_mail` alleen ids, soort, stand en reden (`migraties/1310-care-maand-en-mail.sql:18-20`).
- **Gegevens:** schrijft `care_mail`, `audit_event`; leest `care_contract`, `klant`, `gebruiker`, `care_rapport`, `feature_flag`.
- **Toets:** `care/toets-rapport.mjs:204` (alleen de eigenaar; uit = schaduw, opnieuw mag; aan = één mail; nooit een tweede).
- **Zekerheid:** `[gecontroleerd]`; `stuurViaRelay` en `maakMail` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/carerapporten/:id/verstuur'`, `careMail`, `laatsteMail`, `MAIL`, `rapportMail` | `care/rapport.mjs:522`, `care/rapport.mjs:472`, `care/rapport.mjs:496`, `care/rapport.mjs:106`, `care/rapport.mjs:154` |
| `klantRelay` | `server.mjs:1760` |
