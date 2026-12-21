# Service: gegevens

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van Service

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `werkitem` | Eén ticket, taak uit Linear of dev-item: sleutel, soort, titel, omschrijving, status, `wacht_op`, prioriteit, deadline, eigenaar, maker, klant, project, fase, ouder, labels, bron en `bron_ref`, Linear-velden, `row_version`; later `klaar_op`, moeilijkheid, `orderstatus`, `pool_*`, `volgende_stap`, `opvolg_op`, `oplossing`, `klant_titel`, `klant_ziet`, `product`, `repo`, `link`, `opgepakt_op` | `migraties/1020-werk.sql:32`; kolommen in `migraties/1086-seizoen.sql:7`, `migraties/1099-werk-brug-inkoop.sql:13`, `migraties/1137-stagepool.sql:6`, `migraties/1168-service-los.sql:6`, `migraties/1169-ticket-in-het-kort.sql:3`, `migraties/1319-mijndzt-klopt.sql:6-7`, `migraties/1370-dev-bord.sql:5`, `migraties/1390-support-escalatie.sql:26`; de CHECK op `bron` laatst in `migraties/1435-securitybot.sql:66-67` | geschreven door `werk/routes.mjs`, `werk/spiegel.mjs`, `werk/support.mjs`, `werk/storing.mjs`, `werk/stagepool.mjs`, `werk/terugkerend.mjs`, `klus/templates.mjs`, `werk/overleg.mjs` (de eigenaar bij een overdracht en `gewijzigd` bij een antwoord, `werk/overleg.mjs:105`, `werk/overleg.mjs:214`) en via `maakTicket` door andere modules; gelezen door bijna elk bestand van Service en door veel andere modules (zie [inventaris/tabellen](../../../inventaris/tabellen/tabellen.md)) |
| `werkbericht` | Het werklog: soort `mail_in`, `mail_uit`, `notitie`, `gebeurtenis`, `contact`, `portaal`; intern of niet, auteur, tekst, `wijziging` (jsonb), `linear_id` | `migraties/1020-werk.sql:69`; soorten in `migraties/1168-service-los.sql:8-10` en `migraties/1222-mijn-gesprek.sql:15-17` | `werk/routes.mjs`, `werk/spiegel.mjs`, `werk/support.mjs`, `werk/storing.mjs`, `werk/stagepool.mjs`, `werk/lezers.mjs`, `werk/signalen.mjs`; `werk/overleg.mjs` schrijft een gebeurtenis bij een overdracht en een interne notitie bij een antwoord op Vraag update (`werk/overleg.mjs:114`, `werk/overleg.mjs:213`) |
| `werk_alias` | Oude sleutels van een item | `migraties/1020-werk.sql:85` | `werk/spiegel.mjs`, `werk/routes.mjs`, `werk/support.mjs`, `werk/lezers.mjs` |
| `werk_uur` | Koppeling uur aan item | `migraties/1020-werk.sql:91` | `werk/routes.mjs`; ook Uren |
| `werkrelatie` | Relaties blokkeert, gerelateerd, dubbel van | `migraties/1020-werk.sql:99` | `werk/spiegel.mjs`, `werk/routes.mjs` |
| `werk_linear_project` | Welk Linear-project bij welk DZT-project hoort | `migraties/1020-werk.sql:109` | `werk/spiegel.mjs`, `werk/lezers.mjs` |
| `werk_spiegel` | De stand van de spiegel (één rij): cursor, laatste volle ronde, `overstap_op` | `migraties/1020-werk.sql:121`; `overstap_op` in `migraties/1099-werk-brug-inkoop.sql:8` | `werk/spiegel.mjs`, `werk/routes.mjs` |
| `werkbijlage`, `werkbijlage_item` | Bestanden uit Linear als bytea; welk item welk bestand noemt | `migraties/1045-werk-bijlagen.sql:7`, `migraties/1045-werk-bijlagen.sql:24` | `werk/spiegel.mjs`, `werk/routes.mjs` |
| `werklabel` | De lijst van labels | `migraties/1120-werk-labels.sql:7` | `werk/routes.mjs` |
| `werk_push` | Eén push per inboxregel met de stand | `migraties/1121-werk-push.sql:9` | `werk/push.mjs` |
| `werk_terugkerend` | Sjablonen van terugkerende tickets | `migraties/1122-werk-terugkerend.sql:9` | `werk/routes.mjs`, `werk/terugkerend.mjs`; `werk/overleg.mjs` zet de eigenaar bij een overdracht (`werk/overleg.mjs:110`) |
| `support_bericht` | De supportmail, alleen voor Service | `migraties/1126-support-alleen-inname.sql:10` | gevuld door de Gmail-sync (module mail-kern); gelezen door `werk/support.mjs` |
| `werk_mail` | Welk gesprek in de supportmailbox bij welk ticket hoort | `migraties/1127-werk-intake.sql:8` | `werk/support.mjs` |
| `werk_mail_in` | Elk bericht één keer bekeken, met stand en uitkomst | `migraties/1127-werk-intake.sql:19` | `werk/support.mjs` |
| `werk_ruis` | Overig op support, ook uit de brug | `migraties/1127-werk-intake.sql:29`; `linear_id` en `tekst` in `migraties/1357-support-overig.sql:4-7` | `werk/support.mjs`, `werk/spiegel.mjs` |
| `werk_antwoord` | Antwoordconcepten in Gmail, hooguit één open per ticket | `migraties/1128-werk-antwoord.sql:5` | `werk/support.mjs` |
| `apparaat`, `apparaat_melding` | Apparaten uit de monitoring en hun meldingen | `migraties/1135-storingen.sql:8`, `migraties/1135-storingen.sql:23`; `project_id`, `projectdoc_id`, soort `monitoring` en `tekst` in `migraties/1140-triage-hardware.sql:7-13` | `werk/storing.mjs`, `werk/routes.mjs`; ook Care, Mijn DZT, Vraag DZT |
| `werk_uitleg` | Eén uitleg met AI per ticket | `migraties/1170-ticket-uitleg.sql:4` | `werk/routes.mjs` |
| `opmerking_foto` | Foto's bij een werkbericht of een opmerking op een projecttaak | `migraties/1298-opmerking-foto.sql:6` | `werk/foto.mjs`, `werk/routes.mjs` |
| `werk_troubleshoot` | Vragen en antwoorden van Troubleshoot; `duim` voor Vraag DZT | `migraties/1336-troubleshoot.sql:6`; `duim` in `migraties/1344-vraagdzt.sql:31` | `werk/troubleshoot.mjs`; `vraagdzt/vraag.mjs` |
| `support_dienst` | Het rooster per week | `migraties/1390-support-escalatie.sql:7` | `werk/escalatie.mjs`; ook `beveiliging/bot.mjs` via `dienstNu` |
| `support_escalatie` | Elke trap per ticket, ook in de schaduw | `migraties/1390-support-escalatie.sql:15` | `werk/escalatie.mjs` |
| `triage_actie` | Wat de triagezeef besloot en deed | `migraties/505-triage.sql:4` | `triage/ronde.mjs`, `triage/routes.mjs`; gelezen door `scripts/triage.mjs` (`scripts/triage.mjs:34`) |
| `werk_updatevraag` | Een verzoek om een update: soort (`werkitem` of `projectstap`), doel, van, aan, vraag (hooguit 300 tekens), gevraagd, antwoord (1 tot 4000 tekens), beantwoord en door wie; hooguit één open verzoek per stuk werk | `migraties/1168-service-los.sql:14-28` | `werk/overleg.mjs` (SVC-61, SVC-62); gelezen door `werk/routes.mjs:403`, `werk/routes.mjs:688` |
| `werk_overdracht` | Een geplande overdracht: van wie, ontvangers (1 tot 10), namen zonder account, ingang, maker, gestopt, uitgevoerd, `row_version`; hooguit één lopende per collega | `migraties/1168-service-los.sql:35-47` | `werk/overleg.mjs` (SVC-63, SVC-64); gelezen door `werk/routes.mjs:102` |
| `werk_overdracht_keuze` | Een eigen keuze per stuk werk in een overdracht | `migraties/1168-service-los.sql:48-56`; soort `projectleider` in `migraties/1186-overdracht-leider-heropen.sql:3-4` | `werk/overleg.mjs` (SVC-63) |
| `werk_overdracht_regel` | Per stuk werk één regel van de uitvoering: van, naar, resultaat, reden, op | `migraties/1168-service-los.sql:57-67`; soort `projectleider` in `migraties/1186-overdracht-leider-heropen.sql:5-6` | `werk/overleg.mjs` (SVC-63, SVC-64) |

De regelnummers van `CREATE TABLE` en `ADD COLUMN` zijn nageteld in de migraties `[gecontroleerd]`; die voor 1086, 1168, 1169, 1222, 1319, 1344 en 1435 komen uit `grep` op die bestanden.

## Tabellen van andere modules die Service gebruikt

| Tabel | Hoe | Vindplaats |
|---|---|---|
| `klant`, `project`, `projectfase`, `projectstap`, `projectstap_opmerking` | lezen; `projectfase` ook schrijven door de spiegel | `werk/routes.mjs:34`, `werk/spiegel.mjs:201` |
| `care_contract` | lezen (Care-klant, verbruik, Paraat of All-in) | `werk/kern.mjs:17`, `werk/routes.mjs:342`, `werk/escalatie.mjs:41` |
| `projectdoc` | lezen; een nieuwe regel met stand `check` vanuit de storingen | `werk/storing.mjs:113`, `werk/routes.mjs:370` |
| `uur`, `taak`, `timer` | schrijven en lezen via de urenkern | `werk/routes.mjs:776`, `werk/routes.mjs:789` |
| `kennis_item` | lezen | `werk/support.mjs:383`, `klus/templates.mjs:67` |
| `mail_threads`, `mail_messages`, `mail_thread_linear`, `mailbox_grants`, `app_users`, `mail_weging`, `mailboxes` | lezen | `werk/routes.mjs:52-61`, `werk/support.mjs:126` |
| `klant_toegang` | lezen (Mijn DZT) | `werk/routes.mjs:394`, `werk/routes.mjs:605` |
| `inbox`, `push_toestel` | schrijven en lezen; Vraag update en de overdracht melden met soort `update` (`migraties/1168-service-los.sql:29-30`) | `werk/push.mjs:27-30`, `werk/escalatie.mjs:91`, `werk/stagepool.mjs:59`, `werk/overleg.mjs:124`, `werk/overleg.mjs:175`, `werk/overleg.mjs:216` |
| `teambord_modus` | lezen (afwezig) | `werk/escalatie.mjs:77` |
| `projectstap`, `project`, `projectstap_opmerking` | schrijven door de overdracht (eigenaar, `nog_naar_notion`, `leider_id`, `row_version`) en door een gevraagde update (opmerking) | `werk/overleg.mjs:107-109`, `werk/overleg.mjs:121`, `werk/overleg.mjs:215` |
| `gebruiker`, `rol_permissie` | lezen (`TEAM`) | `werk/kern.mjs:459-460` |
| `audit_event` | schrijven (via `audit`), lezen (daglimiet van Leg uit, vergelijk) | `werk/routes.mjs:516`, `werk/spiegel.mjs:466` |
| `instelling` | lezen en schrijven (`troubleshoot`) | `werk/troubleshoot.mjs:145`, `werk/troubleshoot.mjs:296` |
| `feature_flag` | lezen; schrijven door de overstap en de scripts | `werk/spiegel.mjs:412`, `werk/escalatie-schakelaar.mjs:12`, `scripts/triage.mjs:16` |
| `externe_ref` | lezen (koppeling via Notion) | `werk/spiegel.mjs:226` |

## Sequences en triggers

- Sequence `werk_ser`: de SER-nummering; de overstap zet hem op het hoogste nummer (`migraties/1020-werk.sql:30`, `werk/spiegel.mjs:407-409`).
- Trigger `werkitem_inbox`: een toewijzing meldt de nieuwe eigenaar, niet als hij het zelf deed (`migraties/1080-inbox.sql:38-47`).
- Trigger `werkbericht_inbox`: een opmerking meldt wie met @naam genoemd is en de eigenaar; een bericht van de klant zonder eigenaar meldt de techlead en de eigenaar van het bedrijf (`migraties/1222-mijn-gesprek.sql`; e-mailadres in de trigger niet overgenomen).
- Trigger `werkitem_klaar_op`: zet `klaar_op` bij Klaar en wist hem bij heropenen (`migraties/1086-seizoen.sql:12-18`).
- Trigger `werkitem_pool_review`: Review van een pooltaak meldt de aanvrager (`migraties/1137-stagepool.sql:18-25`).
- Trigger `werkitem_opgepakt`: zet `opgepakt_op` de eerste keer dat er een eigenaar komt (`migraties/1390-support-escalatie.sql:26-31`).
- Trigger `werkitem_triage_inbox`: een nieuw triageticket meldt de techlead, alleen als het telt en binnen werktijd (`migraties/1456-triage-filter.sql`).

## Eenheden en vaste afspraken

- Prioriteit 0 tot 4: 0 geen, 1 urgent, 2 hoog, 3 normaal, 4 laag (`migraties/1020-werk.sql:40`).
- Statussen met een vaste categorie: triage, backlog, todo (open), bezig, review, wacht (gestart), klaar (afgerond), geannuleerd, dubbel (geannuleerd). Code kijkt naar de categorie (`werk/kern.mjs:2-12`).
- `wacht_op` is gezet als en alleen als de status wacht is (`migraties/1020-werk.sql:58`).
- Datums als `YYYY-MM-DD`; dagen in de tijdzone `Europe/Amsterdam` (`werk/kern.mjs:45`).
- Minuten voor uren en werktijd; dagen stil als kalenderdagen (`werk/kern.mjs:370-372`).
- `orderstatus`: 1 offerte, 2 akkoord, 3 besteld, 4 bevestigd, 5 binnen (`migraties/1099-werk-brug-inkoop.sql:10-13`).
- Rechten van de runtime op de database: geen DELETE op `werk_updatevraag`, `werk_overdracht` en `werk_overdracht_regel`, wel op `werk_overdracht_keuze` (`migraties/1168-service-los.sql:71-76`). Geen DELETE op `werkitem`, `werkbericht`, `werklabel`, `werkbijlage`, `opmerking_foto`; wel op `werkrelatie`, `werk_uur`, `werkbijlage_item`, `werk_ruis`, `support_dienst` (`migraties/1020-werk.sql:139-147`, `migraties/1045-werk-bijlagen.sql:33-37`, `migraties/1120-werk-labels.sql:22-26`, `migraties/1298-opmerking-foto.sql:19-22`, `migraties/1357-support-overig.sql:9-11`, `migraties/1390-support-escalatie.sql:48-51`).
