# Verslag en opnames: gegevens

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `wispr_meeting` | Per Wispr-meeting één rij: `meeting_id`, `notitie_id`, `stand` (`notitie` of `prive`), `gelezen_op`; voor het verslag `start`, `eind`, `verslag` (`wacht`, `klaar`, `fout`, `nvt`), `verslag_pogingen`, `verslag_na`, `verslag_fout`, `verslag_op`, `document_id`, `taken`, `draft_id` | `migraties/1050-wispr.sql:4-9`; kolommen in `migraties/1056-verslag.sql:5-14` | geschreven door `wispr/lezer.mjs`, `verslag/verslag.mjs`; gelezen door die en door `verslag/webversie.mjs` en `werk/projectnotitie.mjs:176-177` |
| `stem_toestel` | Per laptop: `gebruiker_id`, `label`, `hash` (SHA-256 van de sleutel), `actief`, `laatst_gezien` | `migraties/1040-stemnotitie.sql:6-12` | `stemnotitie/routes.mjs`, `scripts/stemnotitie.mjs` |
| `stem_notitie` | Per ingesproken notitie (id = de uuid van de laptop en van de notitie): `toestel_id`, `ontvangen_op`, `ingesproken_op`, `ruw` (tot de verwerking), `geheimen` (jsonb), `status` (`ontvangen`, `gepubliceerd`, `gemarkeerd`, `review`, `bewaard`, `vrijgegeven`, `gewist`), `notitie_id`, `voorstel_klant_id`, `score`, `schade` (`oordeel`, `persoonlijk`, `twijfel`), `model`, `prompt_versie`, `pogingen`, `wacht_tot`, `fout` (code), `verwerkt_op` | `migraties/1040-stemnotitie.sql:16-36`; index `migraties/1351-verbeterpunten-indexen-2.sql:12` | `stemnotitie/routes.mjs`, `notities.mjs:46-47`, `notities.mjs:122-123`, `scripts/stemnotitie.mjs` |
| `idee_toestel` | Per iPhone: `label`, `hash` (SHA-256), `actief` | `migraties/971-idee.sql:3-7` | `idee/routes.mjs`, `scripts/idee.mjs` |
| `idee_opname` | Per opname: `ontvangen_op`, `formaat` (`aiff`, `wav`), `bytes`, `seconden`, `status` (`wacht`, `klaar`, `mislukt`), `pogingen`, `wacht_tot`, `fout` (code), `audio_id` en `doc_id` (Drive), `klaar_op`; nooit tekst | `migraties/971-idee.sql:10-22` | `idee/routes.mjs`, `scripts/idee.mjs` |

## Tabellen van andere modules die deze module gebruikt

| Tabel | Wat deze module ermee doet | Gemaakt in (migratie) | Vindplaats |
|---|---|---|---|
| `notitie` | Wispr en stemnotitie schrijven een notitie; verslag leest; beoordelen wijzigt of wist | `020-notities.sql` | `wispr/lezer.mjs:139-141`, `stemnotitie/routes.mjs:111-112`, `stemnotitie/routes.mjs:135-136`, `stemnotitie/routes.mjs:171`, `stemnotitie/routes.mjs:179-180`, `verslag/verslag.mjs:235-239` |
| `klant_document` | Het verslag als rapport met PDF en HTML; bron `verslag` mag sinds 1056; `html` sinds 1246 | `1021-klant-document.sql`; `migraties/1056-verslag.sql:19-20`; `migraties/1246-klant-document-html.sql:4` | `verslag/verslag.mjs:159-161`, `verslag/webversie.mjs:20-23`, `verslag/webversie.mjs:29` |
| `projectstap` | De actiepunten als taak; `dossier_item_id` uniek sinds 1056 | `1046-projectsoort.sql`; `migraties/1056-verslag.sql:23` | `verslag/verslag.mjs:169`, `verslag/verslag.mjs:173-175` |
| `project` | Lezen of het in het portaal staat; `row_version` ophogen | `001-basis.sql` | `verslag/verslag.mjs:165`, `verslag/verslag.mjs:180`, `stemnotitie/routes.mjs:72` |
| `dossier_item` | De stappen uit de notitie lezen | `1007-klantdossier.sql` | `verslag/verslag.mjs:167-168` |
| `notitie_mail` | Het recap-voorstel of de tekst zonder ontvanger | `migraties/1006-notitie-verwerken.sql:8-20`; stand `voorstel` in `migraties/1044-concept-voorstel.sql:10-11` | `verslag/verslag.mjs:191`, `verslag/verslag.mjs:195-196`, `verslag/verslag.mjs:205-206` |
| `mail_drafts` | De revisie lezen; `bron` en `voorstel` zetten | `106-mail-concepten.sql` | `verslag/verslag.mjs:202`, `verslag/verslag.mjs:204` |
| `app_users`, `mailbox_grants`, `mailboxes` | De mailbox van de eigenaar vinden | `101-mail-basis.sql` | `verslag/verslag.mjs:192-193` |
| `gebruiker`, `rol_permissie` | De oppakker vinden; de eigenaar vinden | `001-basis.sql`, `003-identiteit-en-rechten.sql` | `verslag/verslag.mjs:148-149`, `server.mjs:2276`, `server.mjs:2338`, `scripts/stemnotitie.mjs:19` |
| `klant` | Naam bij verslag en status; de index van kandidaten | `001-basis.sql` | `verslag/verslag.mjs:236-237`, `stemnotitie/routes.mjs:60-61`, `stemnotitie/routes.mjs:71` |
| `audit_event` | De audit van verslag en stemnotities | `004-audit-en-idempotentie.sql` | via `audit` (`hulp.mjs:19`) |
| `feature_flag` | De vlaggen `wispr` en `verslag` | `006-koppelingen-en-flags.sql` | via `vlag` (`wispr/lezer.mjs:114`, `verslag/verslag.mjs:234`) |

## Buiten de database

| Plek | Wat | Vindplaats |
|---|---|---|
| Geheim `uren-wispr` | Client, tokens, terugkeeradres en `sinds` van de Wispr-koppeling (waarde niet overgenomen) | `wispr/lezer.mjs:28`, `wispr/lezer.mjs:51-54`, `wispr/lezer.mjs:91` |
| Map `MAP` (`DZT_IDEEEN`, standaard `C:/dzt-ideeen`) | De opname, de WAV in wording en het transcript als JSON, tot ze in Drive staan | `idee/routes.mjs:22`, `idee/routes.mjs:52-54`, `idee/routes.mjs:75`, `idee/routes.mjs:97` |
| Map van het Whisper-model (`DZT_STEMMEN`, standaard `C:/dzt-stemmen`) | De drie modelbestanden | `idee/spraak.mjs:17-19` |
| Google Drive, map `Ingesproken` | De opname als WAV en de notitie als Google Doc | `idee/routes.mjs:23`, `idee/routes.mjs:87-95` |
| De laptop (`%APPDATA%\DZT Stem`) | `config.json` met versleutelde geheimen en de map `wachtrij` | `stemnotitie/laptop/dzt_stem.py:29-31` |

## Eenheden en vaste afspraken

- Tijden in `timestamptz`; datums voor het verslag en voor de prompt van de stemnotitie in de tijdzone `Europe/Amsterdam` (`verslag/verslag.mjs:32-33`, `stemnotitie/routes.mjs:19`, `idee/kern.mjs:142-147`).
- `idee_opname.seconden` in hele seconden, `bytes` in bytes (`idee/routes.mjs:55`).
- `stem_notitie.score` tussen 0 en 1 (`migraties/1040-stemnotitie.sql:27`).
- Foutvelden bevatten alleen een code: `fout` hooguit 40 tekens in `idee_opname` en `stem_notitie`, `verslag_fout` hooguit 100 tekens volgens de code (`migraties/971-idee.sql:19`, `migraties/1040-stemnotitie.sql:33`, `verslag/verslag.mjs:247`).
