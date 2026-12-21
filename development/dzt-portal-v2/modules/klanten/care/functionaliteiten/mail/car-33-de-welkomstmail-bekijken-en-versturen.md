# CAR-33 De welkomstmail bekijken en versturen

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bovenaan `/carerapport` staan de lopende contracten zonder verstuurde welkomstmail. De eigenaar bekijkt de mail zoals hij weg zou gaan en verstuurt hem via de relay aan het contactadres van het contract. Het scherm meldt als dat adres nog geen account in My DZT heeft.
- **Stand in v1:** achter `care.mail` (false): uit = `schaduw`, er gaat niets weg (`care/rapport.mjs:547`, `care/rapport.mjs:484`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; voor ieder ander 404 (`care/rapport.mjs:532`, `care/rapport.mjs:542`).
- **Schermen:** `/carerapport`, kaart "Nieuwe Care-klanten: welkomstmail" met per contract Bekijk; de mail in een afgeschermd `iframe` met knop Verstuur welkomstmail en een vraag ter bevestiging (`care/rapport-scherm.js:22-37`, `care/rapport-scherm.js:50-54`).
- **Routes, functie of taak:** `GET /api/carecontract/:id/welkom` (`care/rapport.mjs:531`), `POST /api/carecontract/:id/welkom` (`care/rapport.mjs:541`); `welkomMail` (`care/rapport.mjs:152`); `careMail` (CAR-31).
- **Regels:** lezen geeft klant, of er een adres is, of dat adres een actief klantaccount met toegang tot die klant heeft, onderwerp, tekst, HTML, de laatste mail en de stand van `care.mail` (`care/rapport.mjs:535-538`). Versturen: het contract op slot, niet voor een democlant (404), een contactadres nodig (400) (`care/rapport.mjs:543-545`). Eén welkomstmail per contract die weg of onderweg is (`migraties/1310-care-maand-en-mail.sql:33`). Het scherm toont alleen lopende contracten waarvan de laatste welkomstmail niet `geaccepteerd`, `bezig` of `onbekend` is (`care/rapport-scherm.js:49-50`). De tekst: vaste alinea's en vier punten over Neryx in de vorm van het contract, met de voornaam van het contact en van de techneut (`care/rapport.mjs:106-152`). Audit `care.mail_welkom` (`care/rapport.mjs:476`).
- **Gegevens:** schrijft `care_mail`; leest `care_contract`, `klant`, `gebruiker`, `klant_toegang`.
- **Toets:** `care/toets-rapport.mjs:218`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/carecontract/:id/welkom'`, `'POST /api/carecontract/:id/welkom'`, `welkomMail` | `care/rapport.mjs:531`, `care/rapport.mjs:541`, `care/rapport.mjs:152` |
| `welkom` (scherm) | `care/rapport-scherm.js:22` |
