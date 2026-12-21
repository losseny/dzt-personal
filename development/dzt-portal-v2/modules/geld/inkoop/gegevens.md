# Inkoop: gegevens

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `inkoopfactuur` | Eén inkoopfactuur: `bericht_id` en `thread_id` (lokale mail, beide mogen leeg sinds 1233), `gmail_thread_id` (uniek) en `gmail_bericht_id`, leverancier, `van_domein`, onderwerp, `ontvangen_op`, `bijlagen` (deel, type, ext, kb; nooit naam of inhoud), `bedrag_cent`, klant, project, `bron` (`regel`, `model`, `label`), `schaduw`, status (`nieuw`, `gecontroleerd`, `betaald`), wie en wanneer gecontroleerd en betaald, `betaald_bron` (`knop`, `label`), `label_gezien_op`, `label_nog_aan`, `label_verplaatst_op`, `label_poging_op`, factuurnummer, factuurdatum, vervaldatum, IBAN, tenaamstelling, betaalkenmerk, betaalwijze, `is_creditnota`, entiteit, `pdf_gelezen_op`, `pdf_code`, `row_version` | `migraties/1059-inkoopfactuur.sql:6-31`; erbij `migraties/1233-inkoop-label.sql:5-15`, `migraties/1234-inkoop-betalen.sql:4-13`, `migraties/1235-inkoop-pdf.sql:3-5`, `migraties/1448-inkoop-label-verplaatst.sql:6`; indexen `migraties/1351-verbeterpunten-indexen-2.sql:13-14` | Alle functies in `inkoop/inkoop.mjs` en `inkoop/exact.mjs`; daarbuiten gelezen door `regels/routes.mjs:45`, `financien/routes.mjs:107`, `klanten/nieuw.mjs:96`, `mail/koppelregel.mjs:93`; geschreven door `scripts/proef.mjs:96` |
| `inkoop_leverancier` | Per leverancier (sleutel `LEV`) het bevestigde IBAN, de tenaamstelling, wie en wanneer | `migraties/1234-inkoop-betalen.sql:17-23` | INK-10 schrijft; INK-07, INK-11, INK-13 lezen; ook `scripts/proef.mjs:100` |
| `inkoop_exact` | Per poging naar Exact: factuur, bron (`knop`, `label`), stand (`gepland`, `bezig`, `geaccepteerd`, `mislukt`, `onbekend`, `schaduw`, `vervallen`), reden, label-code, door, tijden. Nooit adres, onderwerp of PDF | `migraties/1314-inkoop-exact.sql:9-21` | INK-12, INK-03 (plannen), INK-16 (ronde), INK-17 (lezen); getoond in INK-07 en INK-19 |
| `factuur_exact` | Per verkoopfactuur de stand van de verzending naar Exact (`bezig`, `geaccepteerd`, `mislukt`, `onbekend`, `schaduw`) | `migraties/1315-verkoop-exact.sql:5-11` | INK-22 schrijft; `facturen.mjs` leest (module Facturen) |
| `harvest_exact` | Per Harvest-factuur de stand van de verzending naar Exact | `migraties/1375-harvest-betaald-portaal.sql:34-40` | INK-22 |

## Sleutels in `instelling`

| Sleutel | Wat erin staat | Vindplaats |
|---|---|---|
| `inkoop_label` | `laatste`: het moment van de vorige labelronde | `inkoop/inkoop.mjs:116`, `inkoop/inkoop.mjs:176-177` |
| `inkoop_betalen` | Per entiteit `iban` en `max_cent` | `inkoop/inkoop.mjs:38`, `inkoop/inkoop.mjs:332` |
| `inkoop_exact` | `aan`, `adres` | `inkoop/exact.mjs:29`, `inkoop/inkoop.mjs:281`, `inkoop/exact.mjs:238` |
| `verkoop_exact` | `aan`, `adres` | `inkoop/exact.mjs:184`, `inkoop/exact.mjs:244` |
| `bedrijf` (gelezen) | `iban` uit de bedrijfsgegevens als terugval | `inkoop/inkoop.mjs:40` |

De tabel `instelling` is gemaakt in `migraties/011-facturen.sql` (zie [inventaris/tabellen](../../../inventaris/tabellen/tabellen.md)).

## Tabellen van andere modules die deze module gebruikt

| Tabel | Wat deze module ermee doet | Vindplaats |
|---|---|---|
| `mail_actie_beleid` | De sleutel `inkoopfactuur` lezen (`uit`, `schaduw`, `aan`) | `inkoop/inkoop.mjs:113`, `inkoop/inkoop.mjs:222`, `inkoop/exact.mjs:117` |
| `mail_messages`, `mail_threads`, `mailboxes`, `mailbox_grants`, `app_users` | Het bericht van een factuur, het lokale gesprek, de mailbox van de eigenaar en wie de bijlage mag halen | `inkoop/inkoop.mjs:71-72`, `inkoop/inkoop.mjs:143`, `inkoop/inkoop.mjs:419-420`, `inkoop/exact.mjs:141-147` |
| `mail_weging` | Terugvullen: gesprekken met soort `factuur` | `inkoop/inkoop.mjs:223-228` |
| `project`, `klant` | Project en klant van een factuur | `inkoop/inkoop.mjs:32`, `inkoop/inkoop.mjs:77`, `inkoop/inkoop.mjs:250`, `inkoop/exact.mjs:90-91` |
| `gebruiker` | De eigenaar opzoeken op `EIGENAAR` | `inkoop/inkoop.mjs:369`, `server.mjs:1966` |
| `audit_event` | Audit schrijven; de batch zoekt eerdere betaalbestanden in `details.ids` | `inkoop/inkoop.mjs:353-354` |
| `factuur`, `factuur_mail`, `harvest_factuur` | INK-22: lezen en `factuur.overdracht_status` schrijven | `inkoop/exact.mjs:195-203`, `inkoop/exact.mjs:217`, `inkoop/exact.mjs:222` |

## Eenheden en vaste afspraken

- Bedragen in centen: `numeric(20,0)` in de tabel, als tekst naar het scherm, rekenen met BigInt, nooit met een float
  (`migraties/1059-inkoopfactuur.sql:15`, `inkoop/inkoop.mjs:25`, `inkoop/batch.mjs:2-4`).
- Het bedrag staat altijd positief; een creditnota is `is_creditnota` (`migraties/1059-inkoopfactuur.sql:15`, `inkoop/inkoop.mjs:296`).
- Datums als JJJJ-MM-DD; "vandaag" in de tijdzone Europe/Amsterdam (`inkoop/inkoop.mjs:295`, `inkoop/inkoop.mjs:343`).
- IBAN zonder spaties in hoofdletters (`normIban`, `inkoop/batch.mjs:9`; CHECK `migraties/1234-inkoop-betalen.sql:8`).
- De bijlage en de PDF worden nooit bewaard; alleen `bijlagen` (deel, type, ext, kb) en `pdf_code` (`migraties/1059-inkoopfactuur.sql:4`,
  `migraties/1235-inkoop-pdf.sql:2`).
