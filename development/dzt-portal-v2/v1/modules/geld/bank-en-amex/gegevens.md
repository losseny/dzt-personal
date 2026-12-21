# Bank en AMEX: gegevens

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `bank_import` | Elk ingelezen bankbestand: bestandsnaam, sha256, formaat (`camt053` of `abn_tab`), aantallen afschriften, regels, nieuw en niet sluitend, wie | `migraties/021-bank-en-geld.sql:5`; formaat `abn_tab` in `migraties/941-financien.sql:76-77` | geschreven door `bank.mjs:225`, `bank.mjs:243`; gelezen door `financien/routes.mjs:49` |
| `bank_afschrift` | Per afschrift rekening, van, tot, begin- en eindsaldo, einddatum, sluitend | `migraties/021-bank-en-geld.sql:18` | geschreven door `bank.mjs:230`; gelezen door `bank.mjs:264`, `bank.mjs:272` |
| `bank_transactie` | Eén bankregel: sleutel, rekening, boek- en valutadatum, bedrag, valuta, tegenpartij, omschrijving, referentie, `soort` (`amex_afrekening`), gekoppelde factuur met wie en wanneer, `categorie_id` | `migraties/021-bank-en-geld.sql:31`; `categorie_id` in `migraties/022-geld-categorieen.sql:19`; index in `migraties/1351-verbeterpunten-indexen-2.sql:16` | `bank.mjs`; losmaken in `facturen.mjs:605`; gelezen door `financien/routes.mjs:46` |
| `geld_categorie` | Categorieën voor uitgaven, met `actief` | `migraties/022-geld-categorieen.sql:4`; beginlijst regels 9-10 | gelezen door `bank.mjs`, `amex/amex.mjs`, `financien/routes.mjs` |
| `geld_regel` | De onthouden regel per tegenpartij: categorie en voor AMEX soort, btw, land en project | `migraties/022-geld-categorieen.sql:12`; kolommen `amex_*` in `migraties/1291-amex-maand.sql:13-18` | geschreven door `bank.mjs:317`, `amex/amex.mjs:423`; gelezen door `bank.mjs:136`, `amex/amex.mjs:118` |
| `amex_import` | Elk ingelezen AMEX-bestand: bestandsnaam, regels, nieuw, wie | `migraties/017-ritten-export-factuur-amex.sql:40` | geschreven door `ritten.mjs:392`; gelezen door `amex/amex.mjs:390` |
| `amex_transactie` | Eén kaartregel: sleutel, datum, omschrijving, bedrag (positief is afschrijving), kaartlid, referentie, import; `categorie_id`; `soort`, `soort_bron`, `project_id`, `land`, `btw_soort`; `voorstel_soort`, `voorstel_project_id`, `voorstel_reden`, `voorstel_op` | `migraties/017-ritten-export-factuur-amex.sql:48`; `migraties/022-geld-categorieen.sql:20`; `migraties/1291-amex-maand.sql:4-10`; `migraties/1329-amex-voorstel.sql:4-11`; index in `migraties/1351-verbeterpunten-indexen-2.sql:17` | `amex/amex.mjs`, `bank.mjs`, `ritten.mjs`, `amex/fleurmail.mjs`; gelezen door `financien/routes.mjs:51-52`, `reiskosten.mjs:229` |
| `amex_vergoeding` | Per periode het vergoede bedrag, de datum van betaling en wie | `migraties/1291-amex-maand.sql:21` | `amex/amex.mjs` |
| `amex_fleur_mail` | Per periode de stand van de mail aan de boekhouder en een korte reden | `migraties/1330-amex-fleur-mail.sql:3` | `amex/fleurmail.mjs` |
| `instelling` | `amex_periode` (begindag), `amex_vergoeding` (eigen IBAN en naam), `amex_drive` (map), `amex_fleur_mail` (schakelaar), `declaratie_bundel` (adres, alleen gelezen) | `011-facturen.sql` (volgens de inventaris); `amex_fleur_mail` in `migraties/1330-amex-fleur-mail.sql:12` | `amex/amex.mjs:321-323`, `amex/amex.mjs:472`, `amex/amex.mjs:520`, `amex/amex.mjs:526`, `amex/fleurmail.mjs:33`, `amex/fleurmail.mjs:41` |
| `factuur` | Open facturen, betaald zetten bij koppelen | `011-facturen.sql` (volgens de inventaris) | gelezen in `bank.mjs:128`, `bank.mjs:165`, `bank.mjs:187`; geschreven in `bank.mjs:194` (module Facturen is eigenaar) |
| `rit`, `declaratie` | De koppeling `amex_id`; `declaratie` ook voor bonnen met AMEX in het betaalbewijs | `migraties/017-ritten-export-factuur-amex.sql:59`, `migraties/019-declaraties.sql:20` | gelezen in `amex/amex.mjs:116`, `amex/amex.mjs:164`, `bank.mjs:285` |
| `reis_boeking`, `reis`, `mail_messages` | Boekingen uit betaalbewijzen en reizen voor het project bij een hotel of reisachtige regel | `1270-reiskosten-buitenland.sql` (volgens de inventaris), `101-mail-basis.sql` | gelezen in `amex/amex.mjs:162-164`, `amex/amex.mjs:202-203` |
| `uur`, `uur_week`, `gebruiker`, `project`, `klant` | Uren van de eigenaar per dag, ingediende weken, de eigenaar, projecten en klanten | `001-basis.sql`, `009-uren-week.sql` (volgens de inventaris) | alleen gelezen (`amex/amex.mjs:131-132`, `amex/amex.mjs:196`, `amex/amex.mjs:263-265`, `bank.mjs:284`) |
| `audit_event`, `command_receipt` | Audit en de bon per Idempotency-Key | `004-audit-en-idempotentie.sql` (volgens de inventaris) | via `audit` en `muteer` (`server.mjs:1134`) |

## Eenheden en vaste afspraken

- Bedragen in hele centen, als `numeric` in de database en als tekst over JSON; de code rekent met `BigInt` (`bank.mjs:43`, `bank.mjs:68`, `amex/amex.mjs:63-67`).
- Bank: positief is bij, negatief is af (`migraties/021-bank-en-geld.sql:37`). AMEX: positief is een afschrijving, negatief een terugboeking (`migraties/017-ritten-export-factuur-amex.sql:53`). Het teken is dus omgekeerd tussen de twee tabellen.
- Datums als `jjjj-mm-dd`. Een AMEX-periode heeft een sleutel `jjjj-mm`, de naam van de maand waarin hij eindigt (`amex/amex.mjs:3-5`). `amex_vergoeding.maand` is de eerste dag van die maand (`migraties/1291-amex-maand.sql:22`); `amex_fleur_mail.maand` is tekst `jjjj-mm` (`migraties/1330-amex-fleur-mail.sql:4`).
- Btw-soorten: `nl21`, `nl9`, `verlegd`, `buiten_eu`, `geen` (`amex/amex.mjs:28`, `migraties/1291-amex-maand.sql:9`). Land: twee hoofdletters (`migraties/1291-amex-maand.sql:8`).
- `soort_bron`: `rit`, `regel`, `klantdag`, `reis`, `agenda`, `eerder`, `hand` (`migraties/1329-amex-voorstel.sql:5`). Soort en bron zijn samen leeg of samen gevuld (`migraties/1291-amex-maand.sql:10`).
- Tegenpartij-sleutel: `iban:<IBAN>` of `naam:<eerste drie woorden>` (`bank.mjs:133`).
