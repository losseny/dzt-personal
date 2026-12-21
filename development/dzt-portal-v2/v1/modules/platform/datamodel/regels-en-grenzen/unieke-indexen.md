# Datamodel: unieke indexen

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alle `CREATE UNIQUE INDEX` in de migraties (44, uit een telling). Een unieke index met een voorwaarde legt een regel vast van de soort "hooguit één keer". Unieke regels binnen een `CREATE TABLE` (`UNIQUE`, `PRIMARY KEY`) staan hier niet; die staan in de migratie van de tabel.

| Index | Tabel | Vindplaats | Groep |
|---|---|---|---|
| `factuur_regel_uur_eenmaal` | `factuur_regel` | `migraties/011-facturen.sql:67` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `offerte_mail_een_klaar` | `offerte_mail` | `migraties/014-offerte-mail.sql:22` | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `factuur_mail_een_klaar` | `factuur_mail` | `migraties/015-factuur-mail-betaling.sql:45` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `factuur_offerte_eenmaal` | `factuur` | `migraties/015-factuur-mail-betaling.sql:11` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `rit_agenda_eenmaal` | `rit` | `migraties/016-ritten.sql:24` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `rit_dag_eenmaal` | `rit` | `migraties/016-ritten.sql:25` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `factuur_regel_rit_eenmaal` | `factuur_regel` | `migraties/017-ritten-export-factuur-amex.sql:36` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `rit_amex_eenmaal` | `rit` | `migraties/017-ritten-export-factuur-amex.sql:60` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `declaratie_amex_eenmaal` | `declaratie` | `migraties/019-declaraties.sql:27` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `bank_transactie_factuur_eenmaal` | `bank_transactie` | `migraties/021-bank-en-geld.sql:50` | [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `factuur_regel_care_eenmaal` | `factuur_regel` | `migraties/023-care-contracten.sql:23` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `factuur_regel_bon_eenmaal` | `factuur_regel` | `migraties/025-bonnen-doorbelasten.sql:8` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `mail_messages_inbound_version` | `mail_messages` | `migraties/105-mail-v1.sql:23` | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `mail_signatures_default` | `mail_signatures` | `migraties/106-mail-concepten.sql:19` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `mail_verstuurd_eenmaal` | `mail_verstuurd` | `migraties/136-mail-verstuur.sql:17` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `mail_concept_verwijderd_eenmaal` | `mail_concept_verwijderd` | `migraties/137-mail-concept-verwijderd.sql:26` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `kantoor_bericht_een_onderzoek` | `kantoor_bericht` | `migraties/206-kantoor-onderzoek.sql:4` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `offerte_aanvraag_eenmaal` | `offerte` | `migraties/510-offertedossier.sql:10` | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `exact_verzending_pdf_eenmaal` | `exact_verzending` | `migraties/801-exact.sql:24` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `factuur_offerte_eenmaal` | `factuur` | `migraties/1013-termijnen-en-verwijderen.sql:20` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `werkitem_bron` | `werkitem` | `migraties/1020-werk.sql:64` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `stem_notitie_notitie` | `stem_notitie` | `migraties/1040-stemnotitie.sql:36` | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `feedback_week` | `feedback` | `migraties/1062-feedback.sql:34` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `werklabel_naam` | `werklabel` | `migraties/1120-werk-labels.sql:14` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_antwoord_open` | `werk_antwoord` | `migraties/1128-werk-antwoord.sql:15` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `notitie_meeting_dag` | `notitie` | `migraties/1150-meeting-per-dag.sql:4` | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `deal_document_uniek` | `deal` | `migraties/1166-saleskansen.sql:34` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `werk_overdracht_actief` | `werk_overdracht` | `migraties/1168-service-los.sql:47` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_updatevraag_open` | `werk_updatevraag` | `migraties/1168-service-los.sql:27` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `projectstap_extern` | `projectstap` | `migraties/1175-projecttaak-extern.sql:12` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `plek_naam` | `plek` | `migraties/1185-reisrij.sql:23` | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `documenten_extern` | `documenten` | `migraties/1191-documenten.sql:31` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `project_log_extern` | `project_log` | `migraties/1192-projectlog.sql:25` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `offerte_web_besluit_een_akkoord` | `offerte_web_besluit` | `migraties/1232-webofferte.sql:72` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_een` | `offerte_web` | `migraties/1232-webofferte.sql:27` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `declaratie_bron_eenmaal` | `declaratie` | `migraties/1270-reiskosten-buitenland.sql:13` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `care_mail_rapport_een` | `care_mail` | `migraties/1310-care-maand-en-mail.sql:34` | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `care_mail_welkom_een` | `care_mail` | `migraties/1310-care-maand-en-mail.sql:33` | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `inkoop_exact_een` | `inkoop_exact` | `migraties/1314-inkoop-exact.sql:20` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `licentie_een_actueel` | `licentie` | `migraties/1331-project-auto.sql:54` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `neryx_waarneming_open` | `neryx_waarneming` | `migraties/1425-neryx-documentatie.sql:35` | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `verlof_overwerk_week` | `verlof` | `migraties/1550-verlof.sql:41` | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `leverancier_contact_aan` | `leverancier_contact` | `migraties/1587-leveranciers.sql:34` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `leverancier_contact_email` | `leverancier_contact` | `migraties/1587-leveranciers.sql:35` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
