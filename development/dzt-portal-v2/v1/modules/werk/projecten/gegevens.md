# Projecten: gegevens

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De migratie waarin een tabel gemaakt is, komt uit [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md); de kolommen zijn in de migraties nagelopen.

## Eigen tabellen en kolommen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `project` (kolommen van deze module) | `leider_id`, `streefdatum`, `afgerond_op`, `on_hold`, `row_version`; `soort` (tien soorten); `drive_map_id`; `on_hold_reden`; `uitvoerder_id`; `uitvoerdatum`; `alias` | tabel `001-basis.sql`; kolommen `migraties/1020-werk.sql:9-10`, `migraties/1046-projectsoort.sql:5`, `migraties/1262-projectsoort-tender.sql:3-5`, `migraties/1191-documenten.sql:6`, `migraties/1192-projectlog.sql:5`, `migraties/1231-project-uitvoerder.sql:3`, `migraties/1331-project-auto.sql:5`, `migraties/1359-project-alias-doc-geinstalleerd.sql:5` | geschreven door `werk/projecten.mjs`, `werk/projectauto.mjs` en `werk/overleg.mjs` (module Service, de leider bij een overdracht, SVC-64); gelezen door die en vele andere modules |
| `projectfase` | Fases per project: `nr`, `naam`, `doel`, `streefdatum`, `af_op`, `af_door`, `linear_id`, `row_version` | `migraties/1020-werk.sql:13`; samenvoegen verhuist taken mee (`1281-fase-verhuist-mee.sql`) | `werk/projecten.mjs`, `werk/projectauto.mjs`, `werk/projectnotitie.mjs`, `werk/dubbel.mjs` |
| `projectstap` | De projecttaak: fase, `nr`, `tekst`, `zie`, `bron` (`template`, `ai`, `hand`, `linear`, `notion`), `status`, `toegewezen_aan`, `deadline`, `prioriteit`, `omschrijving`, `sleutel`, `linear_id`, `notion_*`, `nog_naar_notion`, `bezig_sinds`, `gewijzigd`, `geescaleerd_op`, `bespreken`, `bespreek_tekst`, `orderstatus`, `wacht_tekst`, `tags`, `extern_bron`, `extern_id`, `eigenaar_naam`, `klant_houder`, `af_op`, `af_door`, `row_version` | `migraties/1046-projectsoort.sql:10`; kolommen `migraties/1054-projecttaken.sql:5-15`, `migraties/1055-projecttaken-notion.sql:6-28`, `migraties/1057-projecttaak-opmerking.sql:14-16`, `migraties/1146-projectstap-bespreken.sql:4`, `migraties/1147-projectstap-bespreektekst.sql:3`, `migraties/1151-projectstap-enige-taak.sql:7`, `migraties/1164-projectstap-nummer-wacht-tags.sql:4-36`, `migraties/1175-projecttaak-extern.sql:5-12`, `1180-projectstap-notion-laatst.sql`, `migraties/1222-mijn-gesprek.sql:12` | `werk/projecten.mjs`, `werk/projecttaken.mjs`, `werk/projectauto.mjs`, `werk/projectnotitie.mjs`; `werk/overleg.mjs` (module Service, SVC-62 en SVC-64); ook vele andere modules (inventaris) |
| `projectstap_relatie` | Wacht op: `van_id`, `naar_id`, `soort` (`blokkeert`) | `migraties/1151-projectstap-enige-taak.sql:12` | `werk/projecten.mjs` |
| `projectstap_opmerking` | Opmerkingen bij een taak, met `voor_klant`; nooit gewijzigd of gewist | `migraties/1057-projecttaak-opmerking.sql:5`; `migraties/1222-mijn-gesprek.sql:13`; tekstgrens `migraties/1190-mcp-limieten.sql:17` | `werk/projecten.mjs`; `werk/overleg.mjs` (module Service, het antwoord op Vraag update, SVC-62) |
| `opmerking_foto` | Een foto bij een opmerking (ticket of projecttaak); altijd intern | `migraties/1298-opmerking-foto.sql:6` | `werk/projecten.mjs` via `werk/foto.mjs` |
| `projectstap_weg` | Notion-pagina's die nog Status Weg moeten krijgen | `migraties/1055-projecttaken-notion.sql:31` | `werk/projecttaken.mjs` |
| `projecttaak_notion` | De stand van de uitwisseling met Notion (één rij): `bron`, `cursor` | `migraties/1055-projecttaken-notion.sql:37` | `werk/projecttaken.mjs`, `server.mjs:2069` |
| `projectvoorstel` | Voorstellen van Vul aan met AI: `soort` (taak, bestel, vraag), `fase_id`, `tekst`, `reden`, `aantal`, `stand` | `migraties/1047-projectvoorstel.sql:5` | `werk/projecten.mjs` |
| `project_partner` | Welke partner welk project ziet | `migraties/1139-partner.sql:8` | `werk/projecten.mjs`, `werk/partner.mjs` |
| `project_log` | Het projectlog: `soort` (acht), `tekst`, `datum`, koppelingen aan taak, ticket, document en Gmail, `bron`, `extern_id`, `door`, `via_claude`, `in_rapport`, `alleen_eigenaar`, `weg` | `migraties/1192-projectlog.sql:7`; `migraties/1241-projectlog-rapport.sql:4-6`; `migraties/1358-mail-projectlog.sql:6-7` | `werk/projectlog.mjs`, `werk/projecten.mjs` (wacht op); ook Mail naar werk en Oplevering |
| `projectnotitie` | Notities die het model verwerkt: `tekst`, `status` (wacht, bezig, klaar, fout), `voorstellen`, `verwerkt`, `fout_code`, `notitie_id`, `bezig_op`, `gemaakt`, `ontvangen` | `migraties/1148-projectnotitie.sql:5`; `migraties/1149-projectmeeting.sql:5`; `migraties/1150-meeting-per-dag.sql:6`; `migraties/1193-offline-ontvangen.sql:7-9` | `werk/projectnotitie.mjs`, `server.mjs:2297` |
| `project_auto` | Per handeling of vraag van de regel uit de agenda: `veld`, `waarde`, `bron_event`, `sleutel`, `stand` (gezet, vraag, schaduw, ongedaan, afgewezen, vervangen), `kandidaten`, `door` | `migraties/1331-project-auto.sql:9` | `werk/projectauto.mjs` |

**Verplaatst (21 december 2026):** de tabellen `werk_updatevraag`, `werk_overdracht`, `werk_overdracht_keuze` en `werk_overdracht_regel` horen met `werk/overleg.mjs` sinds het besluit van Losseny van 21 december 2026 bij Service; zie [gegevens van Service](../service/gegevens.md). Daar staat ook wat de overdracht en het antwoord in `werkitem`, `werkbericht` en `werk_terugkerend` schrijven (`werk/overleg.mjs:105`, `werk/overleg.mjs:110`, `werk/overleg.mjs:114`, `werk/overleg.mjs:213-214`) en dat `row_version` ook op `werk_overdracht` staat. Het lezen van `projectdoc_kabel` via `KABEL_SELECT` (`werk/engineering.mjs:135-139`) hoort met `werk/engineering.mjs` bij Project-documenten; zie [gegevens van Project-documenten](../project-documenten/gegevens.md).

## Tabellen van andere modules die deze module leest of schrijft

| Tabel | Wat de module ermee doet | Vindplaats |
|---|---|---|
| `klant` | lezen; een nieuwe klant maken bij een nieuw project | `werk/projecten.mjs:484` |
| `gebruiker`, `rol_permissie` | lezen: namen, leiders (`leidersVan`), het team (`TEAM`), partners, uitvoerders, mensen bij Notion | `werk/projecten.mjs:43-44`, `werk/kern.mjs:459-460`, `werk/projectauto.mjs:270`, `werk/projecttaken.mjs:212` |
| `project_taak`, `taak` | vier urentaken bij een nieuw project; samenvoegen | `werk/projecten.mjs:489-490`, `werk/dubbel.mjs:47-48` |
| `uur`, `projectstap_uur` | lezen: uren per project, per persoon en per taak | `werk/projecten.mjs:304`, `werk/projecten.mjs:343`, `werk/projecten.mjs:974-975` |
| `werkitem` | tickets bij een project lezen | `werk/projecten.mjs:56-58` |
| `kennis_item` | templates lezen; een template bewaren | `werk/projecten.mjs:116`, `werk/projecten.mjs:699` |
| `klant_document` | rapporten lezen; een PDF delen, zicht, weghalen | `werk/projecten.mjs:418`, `werk/projecten.mjs:544`, `werk/projecten.mjs:554`, `werk/projecten.mjs:562` |
| `notitie`, `notitie_versie`, `wispr_meeting` | meetings maken en aanvullen; lijst | `werk/projectnotitie.mjs:103-116`, `werk/projectnotitie.mjs:176-178` |
| `projectdoc`, `apparaat` | lezen voor de notitieverwerking en de tellingen | `werk/projectnotitie.mjs:76`, `werk/projecten.mjs:396-398` |
| `offerte`, `factuur` | lezen: offertes (met of zonder bedrag), facturen; invoer voor Vul aan met AI | `werk/projecten.mjs:357`, `werk/projecten.mjs:370-371`, `werk/projecten.mjs:1054` |
| `mail_thread_projects`, `mail_threads`, `mail_weging`, `mail_koppelregel`, `mail_messages` | lezen: mail bij het project (eigenaar) en de laatste berichten voor Vul aan met AI | `werk/projecten.mjs:407-413`, `werk/projecten.mjs:1060-1061` |
| `dossier_item` | lezen: afspraken en invoer voor Vul aan met AI | `werk/projecten.mjs:426-429`, `werk/projecten.mjs:1063-1064` |
| `documenten`, `oplevering`, `licentie`, `klant_toegang`, `externe_ref` | lezen voor de projectpagina en de standregel | `werk/projecten.mjs:415-422`, `werk/projecten.mjs:432-433`, `werk/projecten.mjs:344`, `werk/projectauto.mjs:244` |
| `push_toestel`, `app_users` | lezen en bijwerken bij escaleren | `werk/projecten.mjs:245-253` |
| `instelling` | `project_auto` lezen en zetten | `werk/projectauto.mjs:223`, `werk/projectauto.mjs:468` |
| `feature_flag` | de vlaggen van [flags en instellingen](flags-en-instellingen.md) via `vlag` | `hulp.mjs` |
| `audit_event` | schrijven; ook lezen als teller (Vul aan met AI, templates) en als geheugen (Ongedaan na slepen) | `werk/projecten.mjs:166-167`, `werk/projecten.mjs:692`, `werk/projecten.mjs:778` |

## Eenheden en vaste afspraken

- Datums als `JJJJ-MM-DD` (`to_char(…, 'YYYY-MM-DD')`); "vandaag" is de Nederlandse dag (`amsterdam`, `werk/kern.mjs`; `werk/projectlog.mjs:15`).
- Uren in minuten (`duur_min`); bedragen alleen in Geld als centen in tekst (`netto_cent`, `werk/projecten.mjs:373`).
- Prioriteit 1 urgent, 2 hoog, 3 normaal, 4 laag (`werk/projecttaken.mjs:34`, `migraties/1054-projecttaken.sql:11`); inkoop 1 offerte tot 5 binnen (`migraties/1151-projectstap-enige-taak.sql:6`).
- Gelijktijdig wijzigen met `row_version` op `project`, `projectfase` en `projectstap`; een fase of taak wijzigen geeft ook het project een nieuwe versie (`werk/projecten.mjs:272`).
- Taaksleutel `PRO-<n>` uit een sequence vanaf 1000, door een trigger (`migraties/1164-projectstap-nummer-wacht-tags.sql:8-36`).
