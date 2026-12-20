# Datamodel: triggers

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alle `CREATE TRIGGER` in de migraties (46, uit een telling). Een trigger draait voor elke schrijver, ook voor de eigenaar-rol en voor scripts. De functie achter een trigger kan in een latere migratie zijn vervangen; zie [functies in de database](functies-in-de-database.md).

## Alleen toevoegen (10)

De functie `alleen_toevoegen` weigert elke UPDATE en DELETE met de fout `check_violation` (`migraties/004-audit-en-idempotentie.sql:14-17`).

| Trigger | Tabel | Moment | Functie | Vindplaats | Groep |
|---|---|---|---|---|---|
| `audit_alleen_toevoegen` | `audit_event` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/004-audit-en-idempotentie.sql:18` | [DAT-10](../functionaliteiten/platform/dat-10-audit-en-idempotentie.md) |
| `tarief_alleen_toevoegen` | `tarief` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/009-uren-week.sql:63` | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `product_prijs_alleen_toevoegen` | `product_prijs` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/013-producten.sql:29` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `rit_tarief_alleen_toevoegen` | `rit_tarief` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/016-ritten.sql:38` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `rit_doorbelasting_alleen_toevoegen` | `rit_doorbelasting` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/017-ritten-export-factuur-amex.sql:29` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `notitie_versie_alleen_toevoegen` | `notitie_versie` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/020-notities.sql:40` | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `audit_events_alleen_toevoegen` | `audit_events` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/105-mail-v1.sql:58` | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `mail_draft_revisions_alleen_toevoegen` | `mail_draft_revisions` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/106-mail-concepten.sql:61` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `mail_bak_correcties_alleen_toevoegen` | `mail_bak_correcties` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/110-mail-bakken.sql:32` | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `prijsregel_historie_alleen_toevoegen` | `prijsregel_historie` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/1586-productdatabase.sql:52` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |

## Slot (15)

Een slot laat een vaste lijst velden of één overgang toe en weigert de rest; de regels staan bij de groep.

| Trigger | Tabel | Moment | Functie | Vindplaats | Groep |
|---|---|---|---|---|---|
| `uur_slot` | `uur` | BEFORE UPDATE OR DELETE | `uur_slot` | `migraties/001-basis.sql:86` | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `offerteversie_slot` | `offerte_versie` | BEFORE UPDATE OR DELETE | `offerteversie_slot` | `migraties/005-offerteversies.sql:52` | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `factuur_slot` | `factuur` | BEFORE UPDATE OR DELETE | `factuur_slot` | `migraties/011-facturen.sql:85` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `factuur_regel_slot` | `factuur_regel` | BEFORE INSERT OR UPDATE OR DELETE | `factuur_regel_slot` | `migraties/011-facturen.sql:97` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `dzt_operation_identity_guard` | `integration_operations` | BEFORE UPDATE | `dzt_operation_identity_immutable` | `migraties/103-mail-integraties-bord.sql:37` | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `exact_verzending_eenmaal` | `exact_verzending` | BEFORE UPDATE | `exact_verzending_eenmaal` | `migraties/801-exact.sql:30` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `offerte_web_slot` | `offerte_web` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:96` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_slot` | `offerte_web_bestand` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:97` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_slot` | `offerte_web_opmerking` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:98` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_slot` | `offerte_web_besluit` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:99` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_upload_slot` | `offerte_web_upload` | BEFORE UPDATE OR DELETE | `offerte_web_upload_slot` | `migraties/1253-webofferte-upload.sql:35` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `oplevering_akkoord_slot` | `oplevering_akkoord` | BEFORE UPDATE OR DELETE | `oplevering_akkoord_slot` | `migraties/1290-oplevering-akkoord.sql:62` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `offerte_link_slot` | `offerte_link` | BEFORE UPDATE OR DELETE | `offerte_link_slot` | `migraties/1320-offerte-link.sql:55` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_link_slot` | `offerte_link_bezoek` | BEFORE UPDATE OR DELETE | `offerte_link_slot` | `migraties/1320-offerte-link.sql:56` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_link_slot` | `offerte_link_poging` | BEFORE UPDATE OR DELETE | `offerte_link_slot` | `migraties/1320-offerte-link.sql:57` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |

## Melding in de inbox (14)

Deze triggers roepen `inbox_meld` aan (`migraties/1080-inbox.sql:25-29`) en veranderen niets aan de rij zelf.

| Trigger | Tabel | Moment | Functie | Vindplaats | Groep |
|---|---|---|---|---|---|
| `werkitem_inbox` | `werkitem` | AFTER INSERT OR UPDATE OF toegewezen_aan | `werkitem_inbox` | `migraties/1080-inbox.sql:47` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `projectstap_inbox` | `projectstap` | AFTER INSERT OR UPDATE OF toegewezen_aan | `projectstap_inbox` | `migraties/1080-inbox.sql:58` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `werkbericht_inbox` | `werkbericht` | AFTER INSERT | `werkbericht_inbox` | `migraties/1080-inbox.sql:77` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `projectstap_opmerking_inbox` | `projectstap_opmerking` | AFTER INSERT | `projectstap_opmerking_inbox` | `migraties/1080-inbox.sql:92` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `chat_bericht_inbox` | `chat_bericht` | AFTER INSERT | `chat_bericht_inbox` | `migraties/1081-chat.sql:42` | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `werkitem_wacht_inbox` | `werkitem` | AFTER UPDATE OF status | `werkitem_wacht_inbox` | `migraties/1105-inbox-breed.sql:92` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `projectstap_wacht_inbox` | `projectstap` | AFTER UPDATE OF status | `projectstap_wacht_inbox` | `migraties/1105-inbox-breed.sql:83` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `uur_week_inbox` | `uur_week` | AFTER UPDATE OF status | `uur_week_inbox` | `migraties/1105-inbox-breed.sql:24` | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `inlevering_inbox` | `learning.inlevering` | AFTER INSERT OR UPDATE OF status | `learning.inlevering_inbox` | `migraties/1105-inbox-breed.sql:46` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `extra_inbox` | `learning.extra` | AFTER INSERT OR UPDATE OF status | `learning.extra_inbox` | `migraties/1105-inbox-breed.sql:61` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `nieuws_inbox` | `learning.nieuws` | AFTER INSERT | `learning.nieuws_inbox` | `migraties/1105-inbox-breed.sql:70` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `werkrelatie_inbox` | `werkrelatie` | AFTER INSERT | `werkrelatie_inbox` | `migraties/1105-inbox-breed.sql:108` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werkitem_pool_review` | `werkitem` | AFTER UPDATE OF status | `werkitem_pool_review` | `migraties/1137-stagepool.sql:25` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werkitem_triage_inbox` | `werkitem` | AFTER INSERT | `werkitem_triage_inbox` | `migraties/1218-triage-bel.sql:15` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |

## Vult een kolom of schrijft mee (7)

| Trigger | Tabel | Moment | Functie | Vindplaats | Groep |
|---|---|---|---|---|---|
| `werkitem_klaar_op` | `werkitem` | BEFORE INSERT OR UPDATE OF status | `werkitem_klaar_op` | `migraties/1086-seizoen.sql:18` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `projectstap_nummer` | `projectstap` | BEFORE INSERT | `projectstap_nummer` | `migraties/1164-projectstap-nummer-wacht-tags.sql:36` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `offerte_kans_koppel` | `offerte` | BEFORE INSERT OR UPDATE OF klant_id, nummer | `offerte_kans_koppel` | `migraties/1280-offerte-kans-koppelen.sql:21` | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `a_factuur_betaald_gezet` | `factuur` | BEFORE UPDATE OF betaald_op | `factuur_betaald_gezet` | `migraties/1375-harvest-betaald-portaal.sql:18` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `werkitem_opgepakt` | `werkitem` | BEFORE INSERT OR UPDATE OF toegewezen_aan | `werkitem_opgepakt` | `migraties/1390-support-escalatie.sql:31` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `klant_document_zicht` | `klant_document` | BEFORE INSERT | `klant_document_zicht` | `migraties/1430-klantstand-en-zicht.sql:19` | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `prijsregel_bewaar` | `prijsregel` | AFTER INSERT OR UPDATE | `prijsregel_bewaar` | `migraties/1586-productdatabase.sql:51` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |

De volgorde van twee BEFORE-triggers op dezelfde tabel volgt de naam: `a_factuur_betaald_gezet` heet zo om voor `factuur_slot` te draaien (`migraties/1375-harvest-betaald-portaal.sql:17-18`).
