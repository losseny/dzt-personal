# Bank en AMEX: open vragen en niet onderzocht

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

- Is er inmiddels een echte export van ABN AMRO ingelezen en sloot het saldo? Het commentaar zegt dat dat nog niet getoetst was (`bank.mjs:245`; `CLAUDE.md:712`).
- Staat de schakelaar van de mail aan de boekhouder in productie aan? Welke perioden staan in `amex_fleur_mail` op `onbekend` of `bezig`?
- Hoort het inlezen en koppelen van AMEX bij deze module of bij Ritten en reiskosten? In v1 staat het in `ritten.mjs`.
- Mag een privé-regel een categorie krijgen via een onthouden regel (knelpunt 6)?
- Wat moet er gebeuren met een nieuwe regel in een vergoede periode (knelpunt 7)?
- Is de uitzondering voor de collega met de kaart na 1 december 2026 nog nodig in de code (`amex/amex.mjs:25`)?
- Wie gebruikt `GET /api/banktransacties`?

## Buiten de code

- De stand in productie: hoeveel afschriften, regels en vergoedingen er zijn, welke instellingen gezet zijn (`amex_periode`, `amex_vergoeding`, `amex_drive`) en of de Drive-toestemming werkt.
- Of de PDF-lezer op de server draait (Python en PyMuPDF op het pad uit `UREN_PYTHON` of het vaste pad, `amex/pdf.mjs:12-13`).
- Of de CSV-export van AMEX de betaling van de kaart als regel bevat (BNK-18).

## Niet onderzocht

- `drive.mjs`, `sleutel-drive-amex.mjs`, `inkoop/batch.mjs` (`pain001`), `inkoop/inkoop.mjs` (`betaalInstelling`), `kantoor/bronnen.mjs` (`zakelijkVoorChief`), `uren.mjs` (`projectVoorstellen`, `agendaSuggesties`), `declaraties/bundel.mjs`, `mail/planblok.mjs` (`feestdag`), `agenda.mjs` (`leesAgendaKort`) en de relay.
- De rest van `ritten.mjs` buiten de regels 95-141, 169 en 375-440; `ritten/schermen.js` buiten de twee aanroepen.
- `financien/` (module Privé), dat dezelfde tabellen leest.
- `docs/` is niet gericht doorzocht op deze module.
- De toetsbestanden zijn alleen op de koppen en de genoemde regels gelezen.
- Het plan `amex-en-maandafsluiting-24nov.md` en de andere plannen staan buiten de repo.
