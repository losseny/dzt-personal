# Payroll: regels en grenzen

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Altijd

- **Een regel, geen AI.** Er wordt geen model aangeroepen (`payroll/payroll.mjs:8`, `payroll/payroll.mjs:218`); de taak heeft soort
  `regel` (`achtergrond.mjs:47`). Het concept krijgt wel `bron = 'ai'` (`payroll/payroll.mjs:155`).
- **Vaste ontvangers.** Het salarisbureau uit de constante `PAYROLL`, de medewerker uit zijn account; nooit uit een model, een scherm
  of een opdracht (`payroll/payroll.mjs:17-18`, `payroll/payroll.mjs:24`, `payroll/payroll.mjs:198`, `payroll/payroll.mjs:209`).
- **Een PDF alleen naar zijn eigen ontvanger.** Een andere ontvanger erbij betekent geen bijlage (PAY-11,
  `payroll/payroll.mjs:283-290`).
- **Het salarisbureau ziet alleen totalen**, geen klanten, projecten, bestemmingen of notities (`payroll/payroll.mjs:10-11`,
  `payroll/payroll.mjs:141-149`).
- **Eén voorstel per maand en per medewerker.** Een rij met `draft_id` wordt niet opnieuw gemaakt (`payroll/payroll.mjs:164`,
  `payroll/payroll.mjs:189`, `migraties/1172-payroll-overzicht.sql:11`).
- **Idempotent.** Vaste sleutels per voorstel (`payroll/payroll.mjs:154`, `payroll/payroll.mjs:198`, `payroll/payroll.mjs:209`); de PDF
  wordt alleen overschreven zolang er geen voorstel is (`payroll/payroll.mjs:196`, `payroll/payroll.mjs:205-206`).
- **Eén Gmail-poging per voorstel.** Eerst `bezig`, daarna de uitkomst; een gevulde stand komt nooit opnieuw
  (`payroll/payroll.mjs:249-253`, `migraties/1541-payroll-gmail.sql:4-5`).

## Nooit

- **Versturen.** De module maakt alleen voorstellen en concepten; versturen blijft de klik van de eigenaar (`payroll/payroll.mjs:17`,
  `payroll/payroll.mjs:220-221`, `mail/naar-gmail.mjs:2-4`).
- **Bonnen tellen.** Sinds 27 november 2026 tellen bonnen niet mee in de payroll (`payroll/payroll.mjs:15-16`,
  `payroll/payroll.mjs:181`).
- **Schooldagen tellen** (`payroll/payroll.mjs:29-32`).

## Audit en log

- De module schrijft zelf geen audit-acties; er staat geen `audit` in `payroll/payroll.mjs`. Of `concepten.maak` en `concepten.bewaar`
  een audit schrijven, is niet gelezen `[onbekend]`.
- In het serverlog alleen de stand (`payroll`) en per voorstel id en code (`payroll_gmail`) (`server.mjs:2035`, `server.mjs:2036-2038`).

## Privacy

- Het overzicht van een medewerker noemt klanten en bestemmingen en gaat daarom alleen naar hemzelf (`payroll/payroll.mjs:280-281`).
- De waarschuwing van PAY-13 noemt namen en weken en is "alleen voor jou"; ze staat ook in het concept aan het salarisbureau en moet
  met de hand worden weggehaald (`payroll/payroll.mjs:230-231`, `payroll/payroll.mjs:255-256`).
