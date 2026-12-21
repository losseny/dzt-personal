# Care: regels en grenzen

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module altijd afdwingt

- **Geld alleen voor de eigenaar.** De contractroutes en de Care-reis vragen `factuur.lezen` of `factuur.schrijven` (`care.mjs:71-72`); rechten die met `factuur.` beginnen blijven alleen bij het account met het e-mailadres van `EIGENAAR` (`server.mjs:322`, `server.mjs:524`). Op het portaal staan de vier contractroutes alleen in de lijst van de eigenaar (`server.mjs:300`).
- **Rapporten alleen voor wie erbij hoort.** De eigenaar, de vaste techneut van het contract en wie het ticket van het rapport op zijn naam heeft; voor ieder ander en voor het agent-account bestaat een rapport niet (404) (`care/rapport.mjs:461-467`). Goedkeuren, heropenen, versturen, zelf maken, de welkomstmail en de contractkaart alleen voor de eigenaar (`care/rapport.mjs:453`, `care/rapport.mjs:523`, `care/rapport.mjs:532`, `care/rapport.mjs:542`, `care/rapport.mjs:560`, `care/rapport.mjs:599`, `care/rapport.mjs:627`, `care/rapport.mjs:636`).
- **Eén keer.** Een termijn hooguit één niet-vrije factuurregel per contract en periode (`migraties/023-care-contracten.sql:23`). Een moment één rij per contract en sleutel (`migraties/1134-care-reis.sql:28`). Een rapport één per contract en periode (`migraties/1221-care-rapport.sql:34`). Een ticket van de reis of van het rapport één per `bronRef` (`care/ronde.mjs:93`, `care/rapport.mjs:397`, `migraties/1134-care-reis.sql:35`). Een welkomstmail per contract en een klaar-mail per rapport die weg of onderweg is (`migraties/1310-care-maand-en-mail.sql:33-34`). Een mailvoorstel van de reis per sleutel (`care/ronde.mjs:75-76`).
- **Geen overlap.** Twee contracten op één project mogen niet in dezelfde periode lopen (`care.mjs:103-105`). Een contract begint na de laatste uurdatum die al op een factuur staat (`care.mjs:157-159`). Het facturatiemodel wisselt niet zolang een contract loopt (`server.mjs:892-895`).
- **Na een factuur vast.** Daarna alleen een einddatum, niet vóór de laatst gefactureerde periode; de velden van de reis blijven vrij (`care.mjs:177-186`).
- **Gelijktijdig.** `row_version` op contract en rapport (`care.mjs:173`, `care/rapport.mjs:574`, `care/rapport.mjs:605`). Een voorstel per contract na elkaar met `pg_advisory_xact_lock(4021, id)` (`care.mjs:236`). Rapport en contract worden `FOR UPDATE` gelezen bij muteren (`care/rapport.mjs:464`, `care/rapport.mjs:543`). De tekst van het model overschrijft geen tekst van een mens (`care/rapport.mjs:445-447`).
- **Nooit wissen.** Een moment gaat op klaar, een rapport blijft staan (`care.mjs:224`, `migraties/1134-care-reis.sql:44-46`, `migraties/1221-care-rapport.sql:45-47`).
- **Niets vanzelf naar de klant.** De reis maakt alleen concepten en tickets (`care/ronde.mjs:6-8`). Het rapport gaat pas naar de klantkaart na goedkeuren door de eigenaar (`care/rapport.mjs:598-617`). Een mail aan de klant alleen op zijn knop of met `care.mail.auto` bij zijn goedkeuren; altijd alleen met `care.mail` aan (`care/rapport.mjs:484`, `care/rapport.mjs:621`).
- **De ontvanger komt alleen uit het contract.** Het adres wordt vlak voor het versturen opnieuw gelezen (`care/rapport.mjs:485-486`, `migraties/1310-care-maand-en-mail.sql:18-20`); de reis gebruikt alleen `contact_email` (`care/ronde.mjs:69`, `care/ronde.mjs:79`).
- **Nooit voor een democlant.** De reis, de rapportronde, de contractlijst voor de eigenaar en de welkomstmail slaan `klant.demo` over (`care/ronde.mjs:27`, `care/rapport.mjs:416`, `care/rapport.mjs:513`, `care/rapport.mjs:544`). `POST /api/carerapporten` en `POST /api/carerapporten/:id/verstuur` controleren dat zelf niet (`care/rapport.mjs:559-568`, `care/rapport.mjs:522-529`).
- **Privacy van het rapport.** Uren alleen als totaal per taak, nooit per persoon of als bedrag (`care/rapport.mjs:18`, `care/rapport.mjs:160`). De poort houdt ticketnummers, IP-adressen, wachtwoorden, bedragen en namen van andere klanten tegen (CAR-24).
- **Log.** Alleen ids, sleutels en codes in het log en in `care_mail` (`care/ronde.mjs:10`, `care/rapport.mjs:18`, `care/rapport.mjs:440`, `care/rapport.mjs:492`).

## Audit-acties die de module schrijft

| Actie | Waar |
|---|---|
| `care.aangemaakt` | `care.mjs:165` |
| `care.gewijzigd` | `care.mjs:194` |
| `care.moment_klaar` | `care.mjs:229` |
| `factuur.concept` | `care.mjs:254` |
| `care.moment` | `care/ronde.mjs:54` |
| `werkitem.nieuw` | `care/ronde.mjs:94` |
| `care.rapport_nieuw` | `care/rapport.mjs:402` |
| `care.mail_welkom`, `care.mail_rapport` | `care/rapport.mjs:476` |
| `care.rapport_bewaard` | `care/rapport.mjs:581` |
| `care.rapport_gecontroleerd` | `care/rapport.mjs:591` |
| `document.opgeslagen` | `care/rapport.mjs:613` |
| `care.rapport_goedgekeurd` | `care/rapport.mjs:617` |
| `care.rapport_heropend` | `care/rapport.mjs:631` |
| `care.rapport_contract` | `care/rapport.mjs:642` |

## Idempotentie

Muterende routes lopen door de mutatielaag van de server met een optionele Idempotency-Key (`server.mjs:1138-1166`). De schermen sturen een sleutel mee bij Voorstel, het contractvenster en Klaar (`sales/schermen.js:1834`, `sales/schermen.js:1879`, `app.js:9023`). Of `/carerapport` er een meestuurt, hangt af van `api` in `dzt-schil.js` (niet gelezen) `[onbekend]`.
