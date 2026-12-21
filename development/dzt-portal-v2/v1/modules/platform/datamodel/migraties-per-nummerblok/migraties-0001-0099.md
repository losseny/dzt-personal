# Datamodel: migraties 1 tot en met 99

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `001-basis.sql` | 140 | `gebruiker`, `klant`, `taak`, `project`, `project_taak`, `uur`, `deal`, `offerte` |  | 1 | 1 |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md), [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md), [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `002-geld-en-minuten.sql` | 21 |  | `deal`, `offerte`, `uur` |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md), [DAT-23](../functionaliteiten/sales/dat-23-offertes.md), [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `003-identiteit-en-rechten.sql` | 22 | `rol_permissie` | `gebruiker` |  |  |  | 23 |  | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `004-audit-en-idempotentie.sql` | 30 | `audit_event`, `command_receipt` | `offerte`, `uur` | 1 | 1 |  |  |  | [DAT-10](../functionaliteiten/platform/dat-10-audit-en-idempotentie.md), [DAT-23](../functionaliteiten/sales/dat-23-offertes.md), [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `005-offerteversies.sql` | 52 | `offerte_versie` | `offerte` | 1 | 1 |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `006-koppelingen-en-flags.sql` | 36 | `feature_flag`, `externe_ref`, `externe_bron` |  |  |  | 1 |  |  | [DAT-11](../functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md), [DAT-12](../functionaliteiten/platform/dat-12-externe-koppelingen-en-archief.md) |
| `007-rechten-runtime-rol.sql` | 27 |  |  | 1 |  |  |  |  |  |
| `008-rollen-uit-harvest.sql` | 12 |  |  |  |  |  |  |  |  |
| `009-uren-week.sql` | 78 | `uur_week`, `timer`, `tarief` | `uur` |  | 1 |  | 5 |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `010-agenda-per-persoon.sql` | 14 | `agenda_auto_run` | `gebruiker` |  |  |  |  |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `011-facturen.sql` | 110 | `instelling`, `factuur`, `factuur_regel`, `factuur_teller` | `klant`, `project` | 2 | 2 |  | 7 |  | [DAT-11](../functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md), [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `012-offerte-calculatie.sql` | 3 |  | `offerte` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `013-producten.sql` | 40 | `product`, `product_prijs` |  |  | 1 |  | 3 |  | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `014-offerte-mail.sql` | 22 | `offerte_mail` |  |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `015-factuur-mail-betaling.sql` | 48 | `factuur_mail` | `factuur` | 1 |  |  | 2 |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `016-ritten.sql` | 42 | `rit`, `rit_tarief` |  |  | 1 |  | 2 |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `017-ritten-export-factuur-amex.sql` | 63 | `rit_export`, `rit_doorbelasting`, `amex_import`, `amex_transactie` | `factuur_regel`, `rit` |  | 1 |  | 4 |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md), [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md), [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `018-toegang-per-persoon.sql` | 12 | `gebruiker_uit` |  |  |  |  | 1 |  | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `019-declaraties.sql` | 29 | `declaratie` |  |  |  |  | 1 |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `020-notities.sql` | 44 | `notitie`, `notitie_versie` |  |  | 1 |  | 1 |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `021-bank-en-geld.sql` | 54 | `bank_import`, `bank_afschrift`, `bank_transactie` |  |  |  |  | 4 |  | [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `022-geld-categorieen.sql` | 20 | `geld_categorie`, `geld_regel` | `amex_transactie`, `bank_transactie` |  |  |  |  |  | [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `023-care-contracten.sql` | 23 | `care_contract` | `factuur_regel` |  |  |  |  |  | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md), [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `024-vertrekadres.sql` | 10 | `gebruiker_vertrekadres` |  |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `025-bonnen-doorbelasten.sql` | 8 |  | `factuur_regel` |  |  |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `026-klant-taal.sql` | 3 |  | `klant` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `027-klant-via.sql` | 5 |  | `klant` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `028-rit-parkeerbon.sql` | 6 |  | `declaratie` |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `029-uren-assistent.sql` | 21 | `uur_assistent` | `uur` |  |  | 1 |  |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
