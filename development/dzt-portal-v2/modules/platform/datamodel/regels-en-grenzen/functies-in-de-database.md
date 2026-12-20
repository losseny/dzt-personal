# Datamodel: functies in de database

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alle `CREATE FUNCTION` en `CREATE OR REPLACE FUNCTION` in de migraties, uit een telling. Bij meer dan één vindplaats is de functie later vervangen: de laatste definitie geldt. Wie alleen de eerste migratie leest, leest dus niet de huidige regel.

| Functie | Soort | Draait als eigenaar | Definities |
|---|---|---|---|
| `uur_slot` | trigger | nee | `migraties/001-basis.sql:78`, `migraties/007-rechten-runtime-rol.sql:21` |
| `alleen_toevoegen` | trigger | nee | `migraties/004-audit-en-idempotentie.sql:14` |
| `offerteversie_slot` | trigger | nee | `migraties/005-offerteversies.sql:38`, `migraties/604-offerte-import-verwijderen.sql:6`, `migraties/1013-termijnen-en-verwijderen.sql:25` |
| `factuur_slot` | trigger | nee | `migraties/011-facturen.sql:75`, `migraties/015-factuur-mail-betaling.sql:14`, `migraties/1375-harvest-betaald-portaal.sql:20` |
| `factuur_regel_slot` | trigger | nee | `migraties/011-facturen.sql:88` |
| `dzt_operation_identity_immutable` | trigger | nee | `migraties/103-mail-integraties-bord.sql:25` |
| `offerte_import_versies_wissen` | hulpfunctie | ja (SECURITY DEFINER) | `migraties/604-offerte-import-verwijderen.sql:25` |
| `exact_verzending_eenmaal` | trigger | nee | `migraties/801-exact.sql:27` |
| `learning.ik` | hulpfunctie | nee | `migraties/961-learning.sql:24` |
| `learning.eigenaar` | hulpfunctie | nee | `migraties/961-learning.sql:25` |
| `learning.begeleidt` | hulpfunctie | nee | `migraties/961-learning.sql:37` |
| `learning.zicht` | hulpfunctie | nee | `migraties/961-learning.sql:39` |
| `learning.urenkeurder` | hulpfunctie | ja (SECURITY DEFINER) | `migraties/991-stagiair-uren.sql:16` |
| `learning.op_stage` | hulpfunctie | ja (SECURITY DEFINER) | `migraties/992-stage-keurder.sql:3`, `migraties/994-stage-vlag.sql:5`, `migraties/1312-stage-route-basis.sql:4` |
| `learning.dagplan_af` | hulpfunctie | ja (SECURITY DEFINER) | `migraties/995-dagplan.sql:36` |
| `offerte_import_terug` | hulpfunctie | ja (SECURITY DEFINER) | `migraties/1012-offerte-import-terug.sql:7` |
| `offerte_wissen` | hulpfunctie | ja (SECURITY DEFINER) | `migraties/1013-termijnen-en-verwijderen.sql:41` |
| `zoek_unaccent` | hulpfunctie | nee | `migraties/1060-zoeken-accenten.sql:6` |
| `inbox_ik` | hulpfunctie | nee | `migraties/1080-inbox.sql:21` |
| `inbox_naam` | hulpfunctie | nee | `migraties/1080-inbox.sql:22` |
| `inbox_meld` | hulpfunctie | nee | `migraties/1080-inbox.sql:25`, `migraties/1222-mijn-gesprek.sql:19` |
| `inbox_genoemd` | hulpfunctie | nee | `migraties/1080-inbox.sql:32`, `migraties/1224-noemen-begin.sql:5` |
| `werkitem_inbox` | trigger | nee | `migraties/1080-inbox.sql:38` |
| `projectstap_inbox` | trigger | nee | `migraties/1080-inbox.sql:50`, `migraties/1254-inbox-taak-open.sql:5` |
| `werkbericht_inbox` | trigger | nee | `migraties/1080-inbox.sql:62`, `migraties/1222-mijn-gesprek.sql:26` |
| `projectstap_opmerking_inbox` | trigger | nee | `migraties/1080-inbox.sql:80`, `migraties/1222-mijn-gesprek.sql:49`, `migraties/1254-inbox-taak-open.sql:20` |
| `chat_bericht_inbox` | trigger | nee | `migraties/1081-chat.sql:30`, `migraties/1207-chat-noemen.sql:6` |
| `learning.open_tot` | hulpfunctie | nee | `migraties/1085-learning-per-week.sql:7` |
| `werkitem_klaar_op` | trigger | nee | `migraties/1086-seizoen.sql:12` |
| `uur_week_inbox` | trigger | nee | `migraties/1105-inbox-breed.sql:17`, `migraties/1201-uren-opmerking.sql:5` |
| `learning.inlevering_inbox` | trigger | ja (SECURITY DEFINER) | `migraties/1105-inbox-breed.sql:34` |
| `learning.extra_inbox` | trigger | ja (SECURITY DEFINER) | `migraties/1105-inbox-breed.sql:50` |
| `learning.nieuws_inbox` | trigger | ja (SECURITY DEFINER) | `migraties/1105-inbox-breed.sql:65` |
| `inbox_leider` | hulpfunctie | nee | `migraties/1105-inbox-breed.sql:75` |
| `inbox_vandaag` | hulpfunctie | nee | `migraties/1105-inbox-breed.sql:76` |
| `projectstap_wacht_inbox` | trigger | nee | `migraties/1105-inbox-breed.sql:78`, `migraties/1254-inbox-taak-open.sql:14` |
| `werkitem_wacht_inbox` | trigger | nee | `migraties/1105-inbox-breed.sql:86` |
| `werkrelatie_inbox` | trigger | nee | `migraties/1105-inbox-breed.sql:97` |
| `inbox_fases_laat` | hulpfunctie | nee | `migraties/1105-inbox-breed.sql:113` |
| `werkitem_pool_review` | trigger | nee | `migraties/1137-stagepool.sql:18` |
| `projectstap_nummer` | trigger | nee | `migraties/1164-projectstap-nummer-wacht-tags.sql:26` |
| `werkitem_triage_inbox` | trigger | nee | `migraties/1218-triage-bel.sql:5`, `migraties/1219-triage-bel-dennie.sql:3`, `migraties/1455-triage-bel-zonder-dennie.sql:4`, `migraties/1456-triage-filter.sql:9` |
| `offerte_web_slot` | trigger | nee | `migraties/1232-webofferte.sql:77` |
| `offerte_web_upload_slot` | trigger | nee | `migraties/1253-webofferte-upload.sql:23` |
| `offerte_kans_van` | hulpfunctie | nee | `migraties/1280-offerte-kans-koppelen.sql:9` |
| `offerte_kans_koppel` | trigger | nee | `migraties/1280-offerte-kans-koppelen.sql:15` |
| `oplevering_akkoord_slot` | trigger | nee | `migraties/1290-oplevering-akkoord.sql:60` |
| `offerte_link_slot` | trigger | nee | `migraties/1320-offerte-link.sql:49` |
| `factuur_betaald_gezet` | trigger | nee | `migraties/1375-harvest-betaald-portaal.sql:12` |
| `werkitem_opgepakt` | trigger | nee | `migraties/1390-support-escalatie.sql:27` |
| `klant_document_zicht` | trigger | nee | `migraties/1430-klantstand-en-zicht.sql:13` |
| `prijsregel_bewaar` | trigger | nee | `migraties/1586-productdatabase.sql:45` |

Functies met meer dan één definitie: `uur_slot` (2), `offerteversie_slot` (3), `factuur_slot` (3), `learning.op_stage` (3), `inbox_meld` (2), `inbox_genoemd` (2), `projectstap_inbox` (2), `werkbericht_inbox` (2), `projectstap_opmerking_inbox` (3), `chat_bericht_inbox` (2), `uur_week_inbox` (2), `projectstap_wacht_inbox` (2), `werkitem_triage_inbox` (4).

Functies die de code rechtstreeks aanroept, voor zover gezocht: `offerte_import_terug` (`sales.mjs:277`), `offerte_wissen` (`sales.mjs:864`), `inbox_fases_laat` (`server.mjs:2219`), `inbox_meld` (onder meer `chat/routes.mjs:223`, `werk/escalatie.mjs:138`, `ontvangst/ontvangst.mjs:129`, `kantoor/feedback.mjs:127`, `werk/overleg.mjs:124`), `zoek_unaccent` (`mail/routes.mjs:141`, `werk/support.mjs:380`).

Daarnaast maakt migratie 1586 een tijdelijke functie `pg_temp.tekst` voor haar eigen omzetting (`migraties/1586-productdatabase.sql:94`).
