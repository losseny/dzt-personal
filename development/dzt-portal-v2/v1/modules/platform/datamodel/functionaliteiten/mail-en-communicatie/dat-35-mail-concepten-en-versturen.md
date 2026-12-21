# DAT-35 Mail: concepten, handtekeningen en versturen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De centrale concepten met hun revisies, de handtekeningen, de opdrachten en pogingen van een concept door de assistent, de conceptenstapel en wat verstuurd is.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/106-mail-concepten.sql`, `migraties/114-mail-ai-concepten.sql`, `migraties/121-mail-concept-opdracht.sql`, `migraties/135-mail-concepten-stapel.sql`, `migraties/136-mail-verstuur.sql`, `migraties/137-mail-concept-verwijderd.sql`. Later gewijzigd met ALTER TABLE in `migraties/120-mail-concept-naar-gmail.sql:4`, `migraties/124-mail-afspraak-herinnering.sql:8`, `migraties/1044-concept-voorstel.sql:7`, `migraties/1134-care-reis.sql:33`, `migraties/1136-po.sql:35`, `migraties/1171-payroll.sql:7`, `migraties/1316-voortgang.sql:34`, `migraties/1335-care-onboarding.sql:12`, `migraties/1391-oplevering-mailvoorstel.sql:3`, `migraties/1445-securitybot-melding.sql:35` (per bestand de eerste regel).
- **Regels:**
  - `mail_draft_revisions` is alleen toevoegen: een trigger weigert UPDATE en DELETE en de app-rol heeft die rechten niet (`migraties/106-mail-concepten.sql:61`, `migraties/106-mail-concepten.sql:65`).
  - De app-rol kan een concept en een handtekening niet wissen (`migraties/106-mail-concepten.sql:66`).
  - De app-rol kan een rij in `mail_verstuurd` en in `mail_concept_verwijderd` niet wissen (`migraties/136-mail-verstuur.sql:22`, `migraties/137-mail-concept-verwijderd.sql:32`).
- **Gegevens:** 9 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), beveiliging, care, dag, kantoor, mail, oplevering, orders, payroll, po, salesapp, scripts, vandaag, verslag, voortgang, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `mail_drafts` | `migraties/106-mail-concepten.sql:22` | `id`, `owner_id`, `mailbox_id`, `mode`, `thread_id`, `source_message_id`, `to_addrs`, `cc_addrs`, `bcc_addrs`, `subject`, `body_text`, `quoted_text`, `in_reply_to`, `rfc_references`, `signature_id`, `signature_revision`, `signature_plain`, `signature_html`, `signature_enabled`, `state`, `provider_sync_state`, `revision`, `created_at`, `updated_at` | lezen, toevoegen, wijzigen |
| `mail_draft_revisions` | `migraties/106-mail-concepten.sql:54` | `draft_id`, `revision`, `snapshot`, `created_at` | lezen, toevoegen |
| `mail_signatures` | `migraties/106-mail-concepten.sql:6` | `id`, `owner_id`, `mailbox_id`, `name`, `fields`, `plain`, `html`, `is_default`, `deleted`, `revision`, `updated_at` | lezen, toevoegen, wijzigen |
| `mail_concept_poging` | `migraties/114-mail-ai-concepten.sql:7` | `thread_id`, `versie`, `uitkomst`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_concept_opdracht` | `migraties/121-mail-concept-opdracht.sql:4` | `id`, `thread_id`, `actor_id`, `versie`, `status`, `draft_id`, `code`, `gmail`, `op`, `klaar_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_concept_schaduw` | `migraties/135-mail-concepten-stapel.sql:15` | `thread_id`, `versie`, `model`, `uitkomst`, `ms`, `tekst`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_concept_verborgen` | `migraties/135-mail-concepten-stapel.sql:4` | `actor_id`, `gmail_draft_id`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_concept_verwijderd` | `migraties/137-mail-concept-verwijderd.sql:6` | `actor_id`, `sleutel`, `gmail_draft_id`, `gmail_message_id`, `thread_id`, `status`, `code`, `kopie`, `kop`, `dag`, `gemaakt_op`, `wis_na`, `herstel`, `herstel_sleutel`, `nieuw_draft_id`, `hersteld_op` | lezen, toevoegen, wijzigen |
| `mail_verstuurd` | `migraties/136-mail-verstuur.sql:5` | `actor_id`, `sleutel`, `gmail_draft_id`, `status`, `code`, `gmail_message_id`, `dag`, `op` | lezen, toevoegen, wijzigen |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `mail_draft_revisions_alleen_toevoegen` | `mail_draft_revisions` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/106-mail-concepten.sql:61` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `mail_signatures_default` | `mail_signatures` | `migraties/106-mail-concepten.sql:19` |
| `mail_concept_verwijderd_eenmaal` | `mail_concept_verwijderd` | `migraties/137-mail-concept-verwijderd.sql:26` |
| `mail_verstuurd_eenmaal` | `mail_verstuurd` | `migraties/136-mail-verstuur.sql:17` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| migratie `106-mail-concepten.sql` | `migraties/106-mail-concepten.sql:1` |
| migratie `114-mail-ai-concepten.sql` | `migraties/114-mail-ai-concepten.sql:1` |
| migratie `121-mail-concept-opdracht.sql` | `migraties/121-mail-concept-opdracht.sql:1` |
| migratie `135-mail-concepten-stapel.sql` | `migraties/135-mail-concepten-stapel.sql:1` |
| migratie `136-mail-verstuur.sql` | `migraties/136-mail-verstuur.sql:1` |
| migratie `137-mail-concept-verwijderd.sql` | `migraties/137-mail-concept-verwijderd.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
