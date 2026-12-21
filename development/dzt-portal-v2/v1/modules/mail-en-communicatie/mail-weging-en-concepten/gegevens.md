# Mail-weging-en-concepten: gegevens

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `mail_weging` | Per gesprek het laatste gekeurde oordeel: versie, bak, urgent, reden, keuring, vraag, soort, bewijs, taak, dag, privé, afspraak, vergeten, voor hem, regel, afzender, wanneer de acties bepaald zijn | `migraties/113-mail-weging.sql:3`; kolommen in `116:3`, `118:3-11`, `122:22`, `125:4-6`, `127:3`, `128:5`, `131:4`, `1041:32-36`, `1577:16-21` | geschreven door `mail/weging.mjs:475`, `mail/acties.mjs:280`, `mail/acties.mjs:351`; gelezen door alle bronbestanden behalve `mail/verstuur.mjs`, `mail/verwijder.mjs`, `mail/naar-gmail.mjs`, `mail/adrescheck.mjs` |
| `mail_weging_dag` | Per Amsterdamse dag: aanroepen, gewogen gesprekken, fouten, concepten, wachten, vergeten | `migraties/113-mail-weging.sql:13`; `114:14`, `116:10`, `128:6` | `mail/weging.mjs`, `mail/concepten-ai.mjs`, `mail/stapel.mjs`, `mail/wachten.mjs`; de offertewijziging leest en verhoogt `concepten` (`mail/offertewijziging.mjs:235-236`, MLW-49; verhuisd uit mail-naar-werk op 21 december 2026) |
| `mail_actie_beleid` | Per sleutel de stand uit, schaduw of aan | `migraties/118-mail-acties.sql:12`; sleutels in `123:4-7`, `599:5-9`, `600:3-7`, `606:11`, `1041:40-44` en later | gelezen door `mail/acties.mjs:206`; geschreven door `scripts/mail.mjs:127` |
| `mail_actie` | Eén rij per sleutel per gesprek (id `mailactie:<sleutel>:<gesprek>`): doen, reden, stand, domein, deadline, datum, titel, code, prioriteit | `migraties/118-mail-acties.sql:19`; `119:3-12`, `123:8-11`, `125:7-8`, `129:3-4`, `606`, `983` | geschreven door `mail/acties.mjs:315`, `mail/acties.mjs:327`; gelezen door `mail/acties.mjs:218`, `mail/concepten-ai.mjs:301` |
| `mail_drafts` | Een concept: eigenaar, mailbox, modus, gesprek, bron, ontvangers, onderwerp, tekst, citaat, koppen, handtekening als momentopname, stand, Gmail-spiegel, revisie, bron `mens` of `ai`, voorstel, bijlage | `migraties/106-mail-concepten.sql:22`; `114:3-5`, `120:4-9`, `1044:7`, `1391:4`, `1445:33-38` | `mail/concepten.mjs`, `mail/concepten-ai.mjs`, `mail/concept-opdracht.mjs`, `mail/naar-gmail.mjs`, `mail/stapel.mjs`; gelezen door `scripts/concept-meting.mjs:13-14` |
| `mail_draft_revisions` | Elke revisie van een concept als momentopname; alleen toevoegen | `migraties/106-mail-concepten.sql:54` | `mail/concepten.mjs:154-158` |
| `mail_signatures` | Handtekening per eigenaar en mailbox: velden, platte tekst, HTML, standaard, revisie | `migraties/106-mail-concepten.sql:6` | `mail/concepten.mjs` |
| `mail_concept_poging` | Eén poging per gesprek en versie met uitkomst en reden | `migraties/114-mail-ai-concepten.sql:7`; `124:8-10`, `135:12` | `mail/concepten-ai.mjs:215`, `mail/concepten-ai.mjs:244`, `mail/concepten-ai.mjs:327`; gelezen door `scripts/concept-meting.mjs:8` |
| `mail_concept_opdracht` | AI-concept als opdracht: gesprek, actor, versie, soort, stand, concept, code, Gmail | `migraties/121-mail-concept-opdracht.sql:4`; `124:11-14` | `mail/concept-opdracht.mjs`, `mail/concepten-ai.mjs:216`; gelezen door `scripts/concept-meting.mjs:14` |
| `mail_concept_schaduw` | De schaduwmeting met Haiku per gesprek, versie en model | `migraties/135-mail-concepten-stapel.sql:15` | `mail/concepten-ai.mjs:341` |
| `mail_concept_verborgen` | Welke Gmail-concepten de gebruiker uit de stapel haalde | `migraties/135-mail-concepten-stapel.sql:4` | `mail/stapel.mjs:128-132`, `mail/stapel.mjs:176`, `mail/stapel.mjs:181` |
| `mail_verstuurd` | Eén rij per klik op Verstuur: sleutel, concept, stand, code, Gmail-bericht, dag | `migraties/136-mail-verstuur.sql:5` | `mail/verstuur.mjs` |
| `mail_concept_verwijderd` | Eén rij per klik op Verwijder: versleutelde kopie en kop, `wis_na`, herstel | `migraties/137-mail-concept-verwijderd.sql:6` | `mail/verwijder.mjs` |
| `mail_wacht` | Het wachtoordeel per gesprek | `migraties/116-mail-gevraagd-wachten.sql:4` | `mail/wachten.mjs:39`, `mail/wachten.mjs:118` |
| `mail_samenvatting` | Eén samenvatting per bericht: stand, tekst, bron | `migraties/1361-mail-samenvatting.sql:5`; `1577:7` | `mail/samenvatting.mjs:82`, `mail/samenvatting.mjs:97`; gelezen door `mail/routes.mjs:183`, `mail/routes.mjs:346` |
| `mail_afzender_schaduw` | Per gesprek en versie de bak van het afzendergeheugen naast die van het model | `migraties/1577-mail-zuinig.sql:22` | `mail/weging.mjs:464` |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Gemaakt in (migratie) | Gebruik |
|---|---|---|
| `mail_werkitem` | `migraties/122-mail-werkitem.sql:5` | geschreven door `mail/weging.mjs:490-509`, `mail/stil.mjs:163`, `mail/concepten-ai.mjs:53`; gelezen door `mail/weging.mjs`, `mail/concepten-ai.mjs`, `mail/stapel.mjs`, `mail/stil.mjs` (eigenaar: mail-kern) |
| `mail_bak` | `110-mail-bakken.sql` | geschreven door `mail/weging.mjs:516` (live), `mail/acties.mjs:321` (urgent); gelezen in de weging, concepten, samenvatting en stil |
| `mail_regel_treffer`, `mail_regel` | `migraties/1041-mail-regeltabel.sql:5`, `:23` | geschreven door `mail/weging.mjs:424`; gelezen door `mail/acties.mjs:222` |
| `mail_regel_stand` | `111-mail-regels.sql` | gelezen door `mail/weging.mjs:355`, `mail/concepten-ai.mjs:206` |
| `mail_afzender_regels` | `110-mail-bakken.sql` | gelezen door `mail/acties.mjs:323`, `mail/stil.mjs:89` |
| `mail_filter` | `1360-mail-filter.sql` | gelezen door `mail/samenvatting.mjs:89` |
| `mail_threads`, `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users`, `thread_work_links`, `audit_events`, `operations` | `101-mail-basis.sql` | gelezen door alle bronbestanden; `audit_events` geschreven door `mail/concepten.mjs:160`; `operations` door `once` (`mail/domain.mjs:39-50`) |
| `gmail_connections`, `gmail_sync_state` | `104-mail-gmail.sql` | gelezen door `mail/weging.mjs:354`, `mail/concepten-ai.mjs:204`, `mail/wachten.mjs:70`, `mail/stil.mjs:27` |
| `mail_thread_linear`, `mail_thread_projects` | `107-mail-werk-en-uren.sql` | gelezen door `mail/acties.mjs:219`, `mail/concepten-ai.mjs:269` |
| `keten_mail` | `302-keten-mail.sql` | gelezen door `mail/weging.mjs:373`, `mail/acties.mjs:220` |
| `push_bericht`, `push_toestel` | `117-push-vraag.sql` | gelezen en geschreven door `mail/stil.mjs:175-194` |
| `gebruiker`, `klant`, `project`, `offerte` | `001-basis.sql` | alleen gelezen (`mail/acties.mjs:221`, `mail/acties.mjs:233`, `mail/acties.mjs:268`, `mail/concepten-ai.mjs:266`, `mail/stil.mjs:119`, `mail/wachten.mjs:42`) |
| `offerte_mail` | `014-offerte-mail.sql` | gelezen door `mail/acties.mjs:227` |
| `offerte_inkoop` | `510-offertedossier.sql` | gelezen door `mail/wachten.mjs:44` |
| `instelling` | `011-facturen.sql` | de sleutel `bedrijf`, gelezen door `mail/concepten-ai.mjs:289` |
| `klant_document` | `1021-klant-document.sql` | gelezen door `mail/naar-gmail.mjs:38`, `mail/naar-gmail.mjs:62` |
| `klant_contact` | `1283-klantprofiel-en-contacten.sql` | gelezen door `mail/adrescheck.mjs:44`, `mail/stil.mjs:124` |
| `advisory_treffer` | `1435-securitybot.sql` | gelezen door `mail/stapel.mjs:283` |
| `feature_flag` | `006-koppelingen-en-flags.sql` | via `vlag` (`hulp.mjs`) |

## Eenheden en vaste afspraken

- Datums per Amsterdamse dag als `YYYY-MM-DD` (`mail/weging.mjs:346`, `mail/verstuur.mjs:56`, `mail/stil.mjs:28`).
- Een dag uit een zin (MLW-46) is een kalenderdag `YYYY-MM-DD` ten opzichte van de Amsterdamse dag van het bericht; de week begint op maandag (`mail/cc-dagzin.js:51`, `mail/cc-dagzin.js:115-116`, `mail/cc-dagzin.js:896-901`).
- Werkdagen: maandag tot vrijdag zonder Nederlandse feestdagen (`mail/stil.mjs:30-38`).
- Minuten van een werkitem: alleen 15, 30, 60, 120 of 240 (`mail/weging.mjs:288`, `migraties/129-mail-planblok.sql:14`).
- Ontvangers als JSON-lijst van `{ name, email }`, e-mail in kleine letters (`mail/concepten.mjs:19-30`).
- Een concept-id van Gmail: letters, cijfers, `_` en `-`, hooguit 200 tekens (`mail/stapel.mjs:29`, `migraties/136-mail-verstuur.sql:8`).
- De stand van een voorstel wordt afgeleid, niet bewaard: `state = 'discarded'` is weg, `provider_sync_state = 'in_gmail'` is in Gmail, anders open (`migraties/1044-concept-voorstel.sql:4-6`, `mail/stapel.mjs:260`).
- In logs en tabellen voor Verstuur en Verwijder alleen id's en codes (`migraties/136-mail-verstuur.sql:2`, `migraties/137-mail-concept-verwijderd.sql:2-3`).
