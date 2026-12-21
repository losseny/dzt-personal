# Facturen: gegevens

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `factuur` | Eén factuur of creditnota: klant, project, offerte, soort, `credit_van`, `credit_herfactureren`, status (`concept`, `uitgegeven`, `geannuleerd`), nummer, datum, vervaldatum, btw-behandeling en `btw_bp`, omschrijving, referentie, `row_version`, wie maakte en uitgaf, `snapshot`, `pdf`, `pdf_sha256`, overdracht (status, wie, wanneer), betaling (`betaald_op`, wie, notitie, `betaald_gezet`), termijn, reden van annuleren | `migraties/011-facturen.sql:22-50`; erbij `migraties/015-factuur-mail-betaling.sql:5-9`, `migraties/1013-termijnen-en-verwijderen.sql:17-18`, `migraties/1339-factuur-annuleer-reden.sql:5-7`, `migraties/1375-harvest-betaald-portaal.sql:11`; index `migraties/1350-verbeterpunten-indexen.sql:10` | Gelezen en geschreven door alle routes in `facturen.mjs`; gelezen door `inkoop/exact.mjs`, `bank.mjs`, `kantoor/` via FAC-28 en anderen (zie [koppelingen](koppelingen.md)) |
| `factuur_regel` | De regels: `volgorde`, bron (`uur`, `vrij`, `termijn`, `rit`, `bon`), `uur_id`, `rit_id`, `declaratie_id`, `care_contract_id` met `care_van`, omschrijving, minuten, `prijs_cent`, `bedrag_cent`, `afboek_reden`, `vrij` | `migraties/011-facturen.sql:52-68`; erbij `migraties/017-ritten-export-factuur-amex.sql:31-36`, `migraties/023-care-contracten.sql:21-23`, `migraties/025-bonnen-doorbelasten.sql:4-8` | Geschreven door FAC-03, FAC-04, FAC-06, FAC-11, FAC-13, FAC-14, FAC-18; Care-regels door `care.mjs` (module Care) |
| `factuur_teller` | De nummerteller: `jaar` (in gebruik alleen 0) en `laatste` | `migraties/011-facturen.sql:72` | FAC-14 (`facturen.mjs:523-524`) |
| `factuur_mail` | Per factuur een mailconcept in Gmail: wiens Gmail, aan, onderwerp, bestandsnaam, `pdf_sha256`, `draft_id`, status (`klaar`, `verstuurd`, `weggegooid`, `afwijkend`), reden, tijden, `message_id`. Nooit de mailtekst | `migraties/015-factuur-mail-betaling.sql:28-45` | FAC-22, FAC-25; gelezen door FAC-07 en FAC-10 |
| `factuur_exact` | Per uitgegeven factuur de stand van de automatische verzending naar Exact (`bezig`, `geaccepteerd`, `mislukt`, `onbekend`, `schaduw`) | `migraties/1315-verkoop-exact.sql:5-11` | Geschreven door `inkoop/exact.mjs:195-211` (module Inkoop); gelezen door FAC-07 (`facturen.mjs:270`) |
| `instelling` (sleutel `bedrijf`) | De bedrijfsgegevens voor de factuur als JSON | Tabel: `migraties/011-facturen.sql:16-20` | FAC-27; gelezen door FAC-14, FAC-15, FAC-16. De tabel heeft ook andere sleutels van andere modules |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Wat deze module ermee doet | Gemaakt in | Vindplaats |
|---|---|---|---|
| `harvest_factuur` | Lezen voor het overzicht, de reeks en lijkt dubbel; de kolommen `portaal_betaald_op`, `portaal_betaald_door`, `portaal_betaald_gezet` schrijven (FAC-21) | `migraties/1317-harvest-facturen.sql:7-24`; `ruw` in `migraties/1318-harvest-factuur-ruw.sql:3`; betaald in `migraties/1375-harvest-betaald-portaal.sql:4`, `migraties/1375-harvest-betaald-portaal.sql:10` | `facturen.mjs:37-40`, `facturen.mjs:69-79`, `facturen.mjs:284-289`, `facturen.mjs:521` |
| `klant` | Lezen (btw, adres, taal, betaaltermijn, juridische naam); factuurgegevens schrijven (FAC-12) | `migraties/001-basis.sql`; factuurvelden in `migraties/011-facturen.sql:11-13`, taal `migraties/026-klant-taal.sql`, `migraties/1284-juridische-naam.sql:5`, `migraties/1334-klant-factuur-email.sql:3` | `facturen.mjs:355`, `facturen.mjs:391`, `facturen.mjs:511` |
| `project` | Lezen; `facturatiemodel` en `reisbudget_cent` sturen het voorstel | `migraties/001-basis.sql`; `facturatiemodel` in `migraties/011-facturen.sql:7-8` | `facturen.mjs:173`, `facturen.mjs:176`, `facturen.mjs:342` |
| `uur`, `taak`, `gebruiker` | Lezen voor het voorstel en de regels | `migraties/001-basis.sql` | `facturen.mjs:168-181`, `facturen.mjs:190-194` |
| `rit`, `declaratie` | Lezen via `openRitten` en `openBonnen` en in `detail` | `migraties/016-ritten.sql`, `migraties/019-declaraties.sql` | `facturen.mjs:238-250`, `facturen.mjs:193` |
| `care_contract` | Lezen: uren binnen een contract vallen weg | `migraties/023-care-contracten.sql` | `facturen.mjs:180`, `facturen.mjs:702` |
| `offerte`, `offerte_mail`, `klant_contact` | Lezen voor lijkt dubbel, het offertenummer en de adressen voor de mail | `migraties/001-basis.sql`, `migraties/014-offerte-mail.sql`, `migraties/1283-klantprofiel-en-contacten.sql` | `facturen.mjs:40`, `facturen.mjs:188`, `facturen.mjs:308-319` |
| `po_order` | Het factuurvoorstel lezen en afhandelen (FAC-06) | `migraties/1136-po.sql`; voorstel in `migraties/1338-po-factuurvoorstel.sql:5-11` | `facturen.mjs:445-476` |
| `bank_transactie` | De koppeling aan een factuur losmaken bij terug naar open | `migraties/021-bank-en-geld.sql:44` | `facturen.mjs:605` |
| `audit_event` | Elke wijziging schrijft een auditregel via `audit` uit `hulp.mjs` | `migraties/004-audit-en-idempotentie.sql` | zie [regels-en-grenzen](regels-en-grenzen.md) |

## Eenheden en vaste afspraken

- **Geld:** hele centen, in de database `numeric(20,0)` (`migraties/011-facturen.sql:60-61`); in de code `bigint`, over JSON als tekst (`geld.mjs:1-3`, `facturen.mjs:105-109`). Zie FAC-29.
- **Btw:** tarief in basispunten (`btw_bp`, 2100 is 21%), tussen 0 en 9999 (`migraties/011-facturen.sql:34`); per behandeling `nl` 2100, `verlegd_eu` 0, `export` 0 (`facturen.mjs:23`). Btw één keer op het netto van de hele factuur (`facturen.mjs:105-109`).
- **Uren:** minuten (`factuur_regel.minuten`); bedrag is minuten maal uurtarief gedeeld door 60, één keer afgerond (`facturen.mjs:90`).
- **Km:** hectometers (`km_hm`), op het scherm gedeeld door 10 (`facturen.mjs:131`, `facturen.mjs:367`).
- **Datums:** `date` als tekst `JJJJ-MM-DD` (`db.mjs:10`); vandaag is de datum in Amsterdam (`facturen.mjs:88`).
- **Nummer:** tekst, uniek (`migraties/011-facturen.sql:30`); in de praktijk een doorlopend getal na het hoogste Harvest-nummer (`facturen.mjs:521-525`). Een pro forma heeft geen nummer maar het kenmerk `PF-<id>` (`facturen.mjs:214`).
- **`volgorde` van regels:** uren en vrije regels vanaf 0, ritten vanaf 500, bonnen vanaf 700, nieuwe regels in een concept 1000 (`facturen.mjs:362`, `facturen.mjs:367`, `facturen.mjs:372`, `facturen.mjs:433`). Bij een creditnota is `volgorde` de plek van de regel in de snapshot van het origineel (`facturen.mjs:569-573`).
- **Snapshot:** de vaste kopie bij uitgifte met `factuur`, `klant`, `bedrijf`, `project`, `regels`, `bron_regels` en `totalen` (`facturen.mjs:529-534`).
