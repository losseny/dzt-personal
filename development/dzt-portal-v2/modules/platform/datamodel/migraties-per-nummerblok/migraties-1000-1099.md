# Datamodel: migraties 1000 tot en met 1099

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `1000-offerte-review.sql` | 12 | `offerte_les` | `offerte` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `1001-learning-vragen.sql` | 30 | `learning.stukvragen` | `learning.stuk` |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1002-learning-basis.sql` | 5 |  | `learning.profiel` |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1003-learning-basis-stuk.sql` | 3 |  | `learning.stuk` |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1004-notitie-dynamisch.sql` | 48 | `notitie_vraag`, `notitie_todo` | `notitie` |  |  |  |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1005-notitie-voorbereiding.sql` | 4 |  | `notitie_vraag` |  |  |  |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1006-notitie-verwerken.sql` | 21 | `notitie_mail` | `notitie` |  |  |  |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1007-klantdossier.sql` | 42 | `dossier_item`, `dossier_notion` | `notitie` |  |  | 2 |  |  | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md), [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1008-kennisbank.sql` | 27 | `kennis_item` |  |  |  | 1 |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1009-kennisbank-vraag.sql` | 18 | `kennis_vraag` |  |  |  |  |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1010-groei-rapport.sql` | 24 | `personal_groei.rapport` |  |  |  | 1 |  |  | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `1011-kennis-beeld.sql` | 17 | `kennis_beeld` |  |  |  |  |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1012-offerte-import-terug.sql` | 22 |  |  | 1 |  |  |  |  |  |
| `1013-termijnen-en-verwijderen.sql` | 61 |  | `factuur`, `klant`, `offerte` | 2 |  |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `1014-rollen-team.sql` | 12 |  | `gebruiker`, `rol_permissie` |  |  |  | 1 |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `1015-nieuws-doel.sql` | 62 | `learning.nieuws`, `learning.nieuws_gelezen`, `learning.doel` |  |  |  |  | 1 |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1016-vraag.sql` | 26 | `vraag` |  |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `1020-werk.sql` | 147 | `projectfase`, `werkitem`, `werkbericht`, `werk_alias`, `werk_uur`, `werkrelatie`, `werk_linear_project`, `werk_spiegel` | `project`, `timer` |  |  | 1 | 4 |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md), [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1021-klant-document.sql` | 26 | `klant_document` |  |  |  |  |  |  | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1022-techlead-werk.sql` | 3 |  |  |  |  |  | 1 |  |  |
| `1023-werk-projecten.sql` | 5 |  |  |  |  |  |  |  |  |
| `1030-salesapp.sql` | 10 |  |  |  |  | 1 |  |  |  |
| `1040-stemnotitie.sql` | 39 | `stem_toestel`, `stem_notitie` |  |  |  |  |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1041-mail-regeltabel.sql` | 45 | `mail_regel`, `mail_regel_treffer` | `mail_actie_beleid`, `mail_weging` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1042-regels.sql` | 24 | `regel_treffer` |  |  |  | 1 |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `1043-learning-stage.sql` | 20 | `learning.stage` |  |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1044-concept-voorstel.sql` | 11 |  | `mail_drafts`, `notitie_mail` |  |  |  |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md), [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1045-werk-bijlagen.sql` | 38 | `werkbijlage`, `werkbijlage_item` |  |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1046-projectsoort.sql` | 33 | `projectstap` | `project` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1047-projectvoorstel.sql` | 29 | `projectvoorstel` |  |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1050-wispr.sql` | 13 | `wispr_meeting` |  |  |  | 1 |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1051-notitie-mailvoorstel.sql` | 5 |  |  |  |  | 1 |  |  |  |
| `1052-learning-stage-tekst.sql` | 7 |  | `learning.stage` |  |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1053-dossier-oppakker.sql` | 9 |  | `dossier_item` |  |  | 1 |  |  | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1054-projecttaken.sql` | 15 |  | `projectstap` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1055-projecttaken-notion.sql` | 49 | `projectstap_weg`, `projecttaak_notion` | `projectstap` |  |  | 1 |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1056-verslag.sql` | 27 |  | `klant_document`, `projectstap`, `wispr_meeting` |  |  | 1 |  |  | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md), [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1057-projecttaak-opmerking.sql` | 22 | `projectstap_opmerking` | `projectstap` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1058-zoeken.sql` | 18 |  |  |  |  |  |  |  |  |
| `1059-inkoopfactuur.sql` | 39 | `inkoopfactuur` | `mail_actie_beleid` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1060-zoeken-accenten.sql` | 33 |  |  | 1 |  |  |  |  |  |
| `1062-feedback.sql` | 50 | `feedback` |  |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1065-acquisitie.sql` | 60 | `acquisitie_feit`, `acquisitie_bewijs`, `acquisitie_lead` |  |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `1070-sales-db.sql` | 25 |  | `deal`, `deal_opvolging` |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `1080-inbox.sql` | 98 | `inbox` |  | 8 | 4 |  |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1081-chat.sql` | 47 | `chat_gesprek`, `chat_lid`, `chat_bericht` | `inbox` | 1 | 1 |  |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1082-rinkel.sql` | 24 | `rinkel_sleutel`, `rinkel_gesprek` | `inbox` |  |  |  |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1085-learning-per-week.sql` | 14 |  | `learning.profiel` | 1 |  |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1086-seizoen.sql` | 64 | `seizoen` | `werkitem` | 1 | 1 |  |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1087-seizoen-push.sql` | 22 | `seizoen_push` | `push_toestel` |  |  | 2 |  |  | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md), [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `1088-feedback-claude.sql` | 7 |  | `feedback` |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1091-werk-schrijver.sql` | 8 |  |  |  |  | 1 |  |  |  |
| `1096-tickets-stil.sql` | 6 |  | `linear_stil` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `1098-mail-ticket.sql` | 6 |  | `mail_thread_linear` |  |  |  |  |  | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `1099-werk-brug-inkoop.sql` | 13 |  | `werk_spiegel`, `werkitem` |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
