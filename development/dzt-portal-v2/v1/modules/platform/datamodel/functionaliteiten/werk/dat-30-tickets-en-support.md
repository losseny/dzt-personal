# DAT-30 Tickets en support

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het werkitem (ticket), zijn berichten, oude sleutels, relaties, bijlagen en labels, de spiegel van Linear, terugkerende tickets, de inname uit de supportmailbox, het antwoordconcept, de overdracht, de escalatie, de triage en de hulp van de assistent bij een ticket.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/505-triage.sql`, `migraties/1020-werk.sql`, `migraties/1045-werk-bijlagen.sql`, `migraties/1120-werk-labels.sql`, `migraties/1121-werk-push.sql`, `migraties/1122-werk-terugkerend.sql`, `migraties/1126-support-alleen-inname.sql`, `migraties/1127-werk-intake.sql`, `migraties/1128-werk-antwoord.sql`, `migraties/1168-service-los.sql`, `migraties/1170-ticket-uitleg.sql`, `migraties/1298-opmerking-foto.sql`, `migraties/1336-troubleshoot.sql`, `migraties/1390-support-escalatie.sql`, `migraties/1465-toegang-verbinding.sql`. Later gewijzigd met ALTER TABLE in `migraties/1086-seizoen.sql:7`, `migraties/1099-werk-brug-inkoop.sql:6`, `migraties/1134-care-reis.sql:36`, `migraties/1135-storingen.sql:35`, `migraties/1137-stagepool.sql:6`, `migraties/1152-deel.sql:23`, `migraties/1169-ticket-in-het-kort.sql:3`, `migraties/1186-overdracht-leider-heropen.sql:3`, `migraties/1189-klantportaal.sql:13`, `migraties/1222-mijn-gesprek.sql:15`, `migraties/1281-fase-verhuist-mee.sql:3`, `migraties/1319-mijndzt-klopt.sql:6`, `migraties/1344-vraagdzt.sql:31`, `migraties/1357-support-overig.sql:4`, `migraties/1370-dev-bord.sql:5`, `migraties/1435-securitybot.sql:66`, `migraties/1650-autovacuum-drukke-tabellen.sql:12` (per bestand de eerste regel).
- **Regels:**
  - De app-rol kan een werkitem en een bericht niet wissen: migratie 1020 trekt alle rechten in en geeft lezen, toevoegen en wijzigen terug; op `werkrelatie` en `werk_uur` lezen, toevoegen en wissen (`migraties/1020-werk.sql:139-147`).
  - De eigen nummering van tickets komt uit de reeks `werk_ser` (`migraties/1020-werk.sql:29-30`).
  - Een trigger zet `klaar_op` bij de overgang naar de status `klaar` en maakt het leeg bij elke andere status (`migraties/1086-seizoen.sql:12-18`).
  - Een trigger zet `opgepakt_op` de eerste keer dat een ticket een eigenaar krijgt (`migraties/1390-support-escalatie.sql:26-31`).
  - Een ticket op iemands naam geeft een regel in de inbox, voor een nieuw ticket alleen als het de laatste twee dagen is gemaakt (`migraties/1080-inbox.sql:38-47`).
  - Een ticket uit de stagepool dat op `review` komt geeft een regel in de inbox van de aanvrager (`migraties/1137-stagepool.sql:18-25`).
  - Een nieuw ticket in de triage meldt zich volgens een regel in de database die vier keer is vervangen (`migraties/1218-triage-bel.sql:5`, `migraties/1219-triage-bel-dennie.sql:3`, `migraties/1455-triage-bel-zonder-dennie.sql:4`, `migraties/1456-triage-filter.sql:9`). De laatste versie leest de instelling `dzt.klok`, die volgens het commentaar alleen de toetsen zetten (`migraties/1456-triage-filter.sql:7`, `migraties/1456-triage-filter.sql:10`).
  - `werkitem` heeft een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:12`).
- **Gegevens:** 27 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), beveiliging, care, deel, documenten, hr, inbox, kantoor, kantoorscherm, klanten, klantportaal, mail, orders, scripts, sectie, seizoen, triage, urenapp, urenmcp, vandaag, vraagdzt, webofferte, werk, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1020-werk.sql:1-32` en `:136-150`; `migraties/1080-inbox.sql:1-50`; `migraties/1086-seizoen.sql:8-20`; `migraties/1137-stagepool.sql:14-27`; `migraties/1390-support-escalatie.sql:24-33`; `migraties/1456-triage-filter.sql:1-12`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `werkitem` | `migraties/1020-werk.sql:32` | `id`, `sleutel`, `soort`, `titel`, `omschrijving`, `status`, `wacht_op`, `prioriteit`, `deadline`, `toegewezen_aan`, `gemaakt_door`, `klant_id`, `project_id`, `ouder_id`, `fase_id`, `labels`, `bron`, `bron_ref`, `linear_id`, `linear_bijgewerkt`, `linear_project`, `linear_mijlpaal`, `gemaakt`, `gewijzigd`, `row_version` | lezen, toevoegen, wijzigen |
| `werkbericht` | `migraties/1020-werk.sql:69` | `id`, `werkitem_id`, `gemaakt`, `soort`, `intern`, `auteur_id`, `auteur_naam`, `tekst`, `wijziging`, `linear_id` | lezen, toevoegen, wijzigen |
| `werk_alias` | `migraties/1020-werk.sql:85` | `sleutel`, `werkitem_id` | lezen, toevoegen, wijzigen |
| `werk_spiegel` | `migraties/1020-werk.sql:121` | `id`, `cursor`, `vol_op` | lezen, toevoegen, wijzigen |
| `werkrelatie` | `migraties/1020-werk.sql:99` | `van_id`, `naar_id`, `soort` | lezen, toevoegen, wissen |
| `werk_linear_project` | `migraties/1020-werk.sql:109` | `linear_id`, `naam`, `slug`, `project_id`, `geen`, `methode` | lezen, toevoegen, wijzigen |
| `werkbijlage` | `migraties/1045-werk-bijlagen.sql:7` | `id`, `url`, `naam`, `mime`, `inhoud`, `sha256`, `binnen`, `pogingen`, `fout` | lezen, toevoegen, wijzigen |
| `werkbijlage_item` | `migraties/1045-werk-bijlagen.sql:24` | `werkitem_id`, `bijlage_id`, `titel` | lezen, toevoegen, wissen |
| `werklabel` | `migraties/1120-werk-labels.sql:7` | `id`, `naam`, `gearchiveerd`, `gemaakt`, `row_version` | lezen, toevoegen, wijzigen |
| `werk_push` | `migraties/1121-werk-push.sql:9` | `inbox_id`, `gebruiker_id`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `werk_terugkerend` | `migraties/1122-werk-terugkerend.sql:9` | `id`, `titel`, `omschrijving`, `klant_id`, `care_contract_id`, `toegewezen_aan`, `prioriteit`, `ritme`, `dag`, `actief`, `gemaakt_door`, `gemaakt`, `row_version` | lezen, toevoegen, wijzigen |
| `support_bericht` | `migraties/1126-support-alleen-inname.sql:10` | `id`, `mailbox_id`, `provider_message_id`, `provider_thread_id`, `onderwerp`, `afzender`, `van`, `aan`, `cc`, `reply_to`, `rfc_message_id`, `in_reply_to`, `rfc_references`, `tekst`, `ontvangen`, `labels`, `bijlagen`, `binnen` | lezen, toevoegen, wijzigen |
| `werk_mail` | `migraties/1127-werk-intake.sql:8` | `mailbox_id`, `provider_thread_id`, `werkitem_id`, `gemaakt` | lezen, toevoegen |
| `werk_mail_in` | `migraties/1127-werk-intake.sql:19` | `message_id`, `stand`, `uitkomst`, `merker`, `werkitem_id`, `op` | lezen, toevoegen, wijzigen |
| `werk_ruis` | `migraties/1127-werk-intake.sql:29` | `id`, `message_id`, `onderwerp`, `afzender`, `merker`, `ontvangen`, `ticket_id`, `ticket_door` | alles (lezen, toevoegen, wijzigen, wissen) |
| `werk_antwoord` | `migraties/1128-werk-antwoord.sql:5` | `id`, `werkitem_id`, `mailbox_id`, `provider_thread_id`, `draft_id`, `door`, `gemaakt`, `weg_op` | lezen, toevoegen, wijzigen |
| `werk_overdracht` | `migraties/1168-service-los.sql:35` | `id`, `van_id`, `ontvangers`, `ontbreekt`, `ingang`, `gemaakt_door`, `gemaakt`, `gestopt`, `uitgevoerd`, `row_version` | alles (lezen, toevoegen, wijzigen, wissen) |
| `werk_overdracht_keuze` | `migraties/1168-service-los.sql:48` | `overdracht_id`, `soort`, `doel_id`, `naar_id`, `door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `werk_overdracht_regel` | `migraties/1168-service-los.sql:57` | `overdracht_id`, `soort`, `doel_id`, `van_id`, `naar_id`, `resultaat`, `reden`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `werk_updatevraag` | `migraties/1168-service-los.sql:14` | `id`, `soort`, `doel_id`, `van_id`, `aan_id`, `vraag`, `gevraagd`, `antwoord`, `beantwoord`, `beantwoord_door` | alles (lezen, toevoegen, wijzigen, wissen) |
| `werk_uitleg` | `migraties/1170-ticket-uitleg.sql:4` | `werkitem_id`, `probleem`, `oplossing`, `gemaakt`, `door` | alles (lezen, toevoegen, wijzigen, wissen) |
| `werk_troubleshoot` | `migraties/1336-troubleshoot.sql:6` | `id`, `werkitem_id`, `gebruiker_id`, `vraag`, `stand`, `label`, `antwoord`, `bronnen`, `links`, `waarschuwing`, `code`, `gemaakt`, `klaar` | alles (lezen, toevoegen, wijzigen, wissen) |
| `support_dienst` | `migraties/1390-support-escalatie.sql:7` | `week`, `gebruiker_id`, `vervanger_id` | alles (lezen, toevoegen, wijzigen, wissen) |
| `support_escalatie` | `migraties/1390-support-escalatie.sql:15` | `werkitem_id`, `trap`, `n`, `op`, `stand`, `aan` | alles (lezen, toevoegen, wijzigen, wissen) |
| `toegang_verbinding` | `migraties/1465-toegang-verbinding.sql:5` | `id`, `projectdoc_id`, `project_id`, `gebruiker_id`, `op`, `eind`, `niet_gestopt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `triage_actie` | `migraties/505-triage.sql:4` | `issue`, `soort`, `merker`, `melding_op`, `stand`, `code`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `opmerking_foto` | `migraties/1298-opmerking-foto.sql:6` | `id`, `werkbericht_id`, `stap_opmerking_id`, `mime`, `inhoud`, `door`, `op` | lezen, toevoegen |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `werkitem_inbox` | `werkitem` | AFTER INSERT OR UPDATE OF toegewezen_aan | `werkitem_inbox` | `migraties/1080-inbox.sql:47` |
| `werkitem_klaar_op` | `werkitem` | BEFORE INSERT OR UPDATE OF status | `werkitem_klaar_op` | `migraties/1086-seizoen.sql:18` |
| `werkitem_wacht_inbox` | `werkitem` | AFTER UPDATE OF status | `werkitem_wacht_inbox` | `migraties/1105-inbox-breed.sql:92` |
| `werkitem_pool_review` | `werkitem` | AFTER UPDATE OF status | `werkitem_pool_review` | `migraties/1137-stagepool.sql:25` |
| `werkitem_triage_inbox` | `werkitem` | AFTER INSERT | `werkitem_triage_inbox` | `migraties/1218-triage-bel.sql:15` |
| `werkitem_opgepakt` | `werkitem` | BEFORE INSERT OR UPDATE OF toegewezen_aan | `werkitem_opgepakt` | `migraties/1390-support-escalatie.sql:31` |
| `werkbericht_inbox` | `werkbericht` | AFTER INSERT | `werkbericht_inbox` | `migraties/1080-inbox.sql:77` |
| `werkrelatie_inbox` | `werkrelatie` | AFTER INSERT | `werkrelatie_inbox` | `migraties/1105-inbox-breed.sql:108` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `werkitem_bron` | `werkitem` | `migraties/1020-werk.sql:64` |
| `werklabel_naam` | `werklabel` | `migraties/1120-werk-labels.sql:14` |
| `werk_antwoord_open` | `werk_antwoord` | `migraties/1128-werk-antwoord.sql:15` |
| `werk_overdracht_actief` | `werk_overdracht` | `migraties/1168-service-los.sql:47` |
| `werk_updatevraag_open` | `werk_updatevraag` | `migraties/1168-service-los.sql:27` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `werkbericht_inbox` (elke definitie; de laatste geldt) | `migraties/1080-inbox.sql:62`, `migraties/1222-mijn-gesprek.sql:26` |
| functie `werkitem_inbox` (elke definitie; de laatste geldt) | `migraties/1080-inbox.sql:38` |
| functie `werkitem_klaar_op` (elke definitie; de laatste geldt) | `migraties/1086-seizoen.sql:12` |
| functie `werkitem_opgepakt` (elke definitie; de laatste geldt) | `migraties/1390-support-escalatie.sql:27` |
| functie `werkitem_pool_review` (elke definitie; de laatste geldt) | `migraties/1137-stagepool.sql:18` |
| functie `werkitem_triage_inbox` (elke definitie; de laatste geldt) | `migraties/1218-triage-bel.sql:5`, `migraties/1219-triage-bel-dennie.sql:3`, `migraties/1455-triage-bel-zonder-dennie.sql:4`, `migraties/1456-triage-filter.sql:9` |
| functie `werkitem_wacht_inbox` (elke definitie; de laatste geldt) | `migraties/1105-inbox-breed.sql:86` |
| functie `werkrelatie_inbox` (elke definitie; de laatste geldt) | `migraties/1105-inbox-breed.sql:97` |
| migratie `505-triage.sql` | `migraties/505-triage.sql:1` |
| migratie `1020-werk.sql` | `migraties/1020-werk.sql:1` |
| migratie `1045-werk-bijlagen.sql` | `migraties/1045-werk-bijlagen.sql:1` |
| migratie `1120-werk-labels.sql` | `migraties/1120-werk-labels.sql:1` |
| migratie `1121-werk-push.sql` | `migraties/1121-werk-push.sql:1` |
| migratie `1122-werk-terugkerend.sql` | `migraties/1122-werk-terugkerend.sql:1` |
| migratie `1126-support-alleen-inname.sql` | `migraties/1126-support-alleen-inname.sql:1` |
| migratie `1127-werk-intake.sql` | `migraties/1127-werk-intake.sql:1` |
| migratie `1128-werk-antwoord.sql` | `migraties/1128-werk-antwoord.sql:1` |
| migratie `1168-service-los.sql` | `migraties/1168-service-los.sql:1` |
| migratie `1170-ticket-uitleg.sql` | `migraties/1170-ticket-uitleg.sql:1` |
| migratie `1298-opmerking-foto.sql` | `migraties/1298-opmerking-foto.sql:1` |
| de overige migraties van deze groep | zie Routes, functie of taak |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
