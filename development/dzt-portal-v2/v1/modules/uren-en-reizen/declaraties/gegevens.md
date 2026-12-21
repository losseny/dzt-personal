# Declaraties: gegevens

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `declaratie` | Eén bon: persoon, datum, soort, omschrijving, `bedrag_cent`, `btw_cent`, betaald met, project, notitie, het bestand (`bon`, `bon_type`, `bon_sha256`), `export_id`, `vergoeding_cent`, `amex_id`, `row_version`; later `rit_id`, `concept`, `bron`, `reis_id`, `akkoord`, `akkoord_door`, `akkoord_op` | `migraties/019-declaraties.sql:4-25`; kolommen in `migraties/028-rit-parkeerbon.sql:4`, `migraties/1270-reiskosten-buitenland.sql:10`, `migraties/1270-reiskosten-buitenland.sql:28`, `migraties/1321-declaratie-akkoord.sql:6-7`; soorten in `migraties/1270-reiskosten-buitenland.sql:6-8` en `migraties/1325-reiskosten-tab.sql:6-8`; bedrag 0 bij een concept in `migraties/1270-reiskosten-buitenland.sql:11-12`; indexen in `migraties/019-declaraties.sql:26-27`, `migraties/028-rit-parkeerbon.sql:6`, `migraties/1270-reiskosten-buitenland.sql:13`, `migraties/1321-declaratie-akkoord.sql:8`, `migraties/1350-verbeterpunten-indexen.sql:15-16` | geschreven door `declaraties.mjs` en `declaraties/bundel.mjs` (`akkoord`); ook door `ritten.mjs` (`export_id`, `vergoeding_cent`, `amex_id`, `rit_id`), `reiskosten.mjs` (concepten) en `amex/`; gelezen door `facturen.mjs`, `payroll/payroll.mjs`, `reiskosten.mjs`, `amex/amex.mjs`, `ritten.mjs` (zie [koppelingen](koppelingen.md)) |
| `declaratie_bundel` | Eén rij per verloningsmaand, ontvanger (`vcsw` of `fleur`) en deel: `delen`, `ids` (de bonnen), `stand`, `reden` | `migraties/1321-declaratie-akkoord.sql:12-25` | alleen `declaraties/bundel.mjs` |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Wat deze module ermee doet | Vindplaats |
|---|---|---|
| `instelling` | Leest en schrijft de sleutels `bon_opslag`, `declaratie_bundel` en `declaratie_dagmail` | `declaraties.mjs:39`, `declaraties.mjs:147`, `declaraties/bundel.mjs:36`, `declaraties/bundel.mjs:132-133`, `declaraties/bundel.mjs:244-245`; beginwaarden `migraties/1321-declaratie-akkoord.sql:29-32` |
| `reis_plek` | Schrijft het project per plaats bij het bevestigen van een concept | `declaraties.mjs:106-107`; tabel `migraties/1276-reis-plek-project.sql:8` |
| `reis` | Leest de plaatsen van een reis | `declaraties.mjs:106` |
| `rit` | Leest of een rit met een auto in dezelfde week bestaat | `declaraties.mjs:69-70` |
| `uur_week` | Leest de stand van de week (open, ingediend, goedgekeurd) | `declaraties.mjs:53`, `declaraties/bundel.mjs:63`, `uren.mjs:39-44`, `hulp.mjs:82` |
| `factuur_regel` | Leest of een bon al op een factuurregel staat; de kolom `declaratie_id` komt uit migratie 025 | `declaraties.mjs:54`, `hulp.mjs:85`; `migraties/025-bonnen-doorbelasten.sql:4-8` |
| `project`, `klant`, `gebruiker` | Namen en facturatiemodel voor de lijst om door te belasten; naam en e-mail voor de regel en de mails | `declaraties.mjs:47-50`, `declaraties/bundel.mjs:61`, `declaraties/bundel.mjs:76` |
| `amex_transactie` | Via `koppelAmex` (module Ritten en reiskosten) | `ritten.mjs:136-138` |
| `audit_event` | Via `audit` uit `hulp.mjs`; zie [regels en grenzen](regels-en-grenzen.md) | `declaraties.mjs:91`, `declaraties/bundel.mjs:67` |

## Eenheden en vaste afspraken

- Bedragen in hele centen. De API neemt ze als tekst van 1 tot 9 cijfers (`declaraties.mjs:16`) en geeft ze als tekst terug (`declaraties.mjs:79`). In de database `numeric(12,0)` (`migraties/019-declaraties.sql:10-11`).
- `bedrag_cent` is inclusief btw; `btw_cent` is optioneel en hooguit het bedrag (`migraties/019-declaraties.sql:10-11`, `declaraties.mjs:23`).
- De opslag in basispunten: 1000 is 10 procent (`declaraties.mjs:38`).
- De grens per dag in centen, standaard 7500 (`declaraties/bundel.mjs:39`).
- `maand` van de bundel als `JJJJ-MM`; de periode loopt van de 17e van de vorige maand tot en met de 16e (`migraties/1321-declaratie-akkoord.sql:14`, `declaraties/bundel.mjs:33`, `payroll/payroll.mjs:48`).
- Het bestand als `bytea` in de rij zelf, met type en SHA-256; die drie zijn samen leeg of samen gevuld (`migraties/019-declaraties.sql:15-17`, `migraties/019-declaraties.sql:24`).
- `akkoord`: leeg (nog niet beoordeeld), `auto`, `wacht`, `akkoord` of `afgewezen` (`migraties/1321-declaratie-akkoord.sql:4-6`).
- `stand` van een bundelrij: `gepland`, `bezig`, `geaccepteerd`, `mislukt`, `onbekend` of `schaduw` (`migraties/1321-declaratie-akkoord.sql:19`).
- `vergoeding_cent` en `export_id` worden niet door deze module geschreven, maar door de salarisexport van de module Ritten en reiskosten (`ritten.mjs:338`).
- De datum van een bon is een dag zonder tijd (`migraties/019-declaraties.sql:7`); de dag van de dagmail is de Amsterdamse datum (`declaraties/bundel.mjs:31`, `declaraties/bundel.mjs:130`).
