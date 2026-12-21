# Mail-kern: gegevens

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De migratie bij elke tabel komt uit [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md); de kolommen die later zijn toegevoegd, staan eronder. "Lezen" en "schrijven" gaan over de bronbestanden van deze module.

## Tabellen die deze module beheert

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `mailboxes` | Een mailbox: adres, provider, soort (`gewoon` of `support`), `inname_vanaf` | `101-mail-basis.sql` | schrijft `mail/routes.mjs:574`, `mail/routes.mjs:587`; leest overal |
| `mailbox_grants` | Wie welke mailbox mag: rol `reader` of `editor` | `101-mail-basis.sql` | schrijft `mail/routes.mjs:577`, `mail/routes.mjs:589`; leest in elke toegang |
| `app_users` | De mail-actor per gebruiker (`gebruiker_id`, `migraties/105-mail-v1.sql:7`) | `101-mail-basis.sql` | schrijft `mail/routes.mjs:160-161` |
| `mail_threads` | Een gesprek: Gmail-gesprek, onderwerp, `content_version`, `reviewed_version`, `disposition` | `101-mail-basis.sql` | schrijft `mail/domain.mjs:195-198`, `mail/domain.mjs:214`, `mail/domain.mjs:105` |
| `mail_messages` | Een bericht: richting, koppen, adressen, platte tekst, labels, `inbound_version`, `body_html`, `bijlagen` | `101-mail-basis.sql` (kolommen `migraties/105-mail-v1.sql:10-24`, `migraties/132-mail-bijlagen.sql:4`, `migraties/1355-mail-html.sql:3`) | schrijft `mail/domain.mjs:202-216`, `mail/gmail/index.mjs:163-164`, `mail/gmail/index.mjs:243-247`, `mail/gmail/index.mjs:450`, `mail/gmail/index.mjs:471`; het beheerscript van MLK-55 (`body_plain`, `bijlagen`) `scripts/mail-tekstherstel.mjs:61-62` |
| `mail_read_receipts` | Persoonlijk gelezen, per actor per bericht | `105-mail-v1.sql` | schrijft `mail/routes.mjs:385-387`, `mail/gmail/index.mjs:242` |
| `mail_read_tokens` | Het leesbewijs: actor, gesprek, generatie, berichten, verloop | `105-mail-v1.sql` | schrijft `mail/routes.mjs:366-368`; leest `mail/routes.mjs:379-383` |
| `gmail_connections` | De verbinding: status, versleuteld refresh-token, scope, bundel, generatie | `104-mail-gmail.sql` (bundel `migraties/115-mail-archiveren.sql:4`, `migraties/1125-support-mailbox.sql:12-13`) | schrijft `mail/gmail/index.mjs:87-91`, `mail/gmail/index.mjs:111`, `mail/gmail/index.mjs:123`, `mail/gmail/index.mjs:388` |
| `gmail_sync_state` | De sync per mailbox: modus, history-id, pagina, lease, volgende poging, fouten, aanvullen, vangnet | `104-mail-gmail.sql` (kolommen `migraties/105-mail-v1.sql:45-48`, `migraties/112-mail-folders-sync.sql:12-13`, `migraties/122-mail-werkitem.sql:20`, `migraties/130-mail-stil.sql:9-12`) | schrijft `mail/gmail/index.mjs:92-94`, `mail/gmail/index.mjs:280-391`, `mail/gmail-dienst.mjs:58-71`, `mail/routes.mjs:614`, `mail/routes.mjs:628`, `mail/verzonden.mjs:16`, `mail/verzonden.mjs:22` |
| `gmail_oauth_states` | Een lopende OAuth-flow: state-hash, sessie-hash, verwacht adres, versleutelde verifier, bundel | `104-mail-gmail.sql` (bundel `migraties/115-mail-archiveren.sql:3`) | schrijft `mail/gmail/index.mjs:51-56`, `mail/gmail/index.mjs:71-72` |
| `gmail_quarantine` | Berichten die niet te verwerken waren, met reden en teller | `104-mail-gmail.sql` | schrijft `mail/gmail/index.mjs:144-146` |
| `mail_sync_labels` | De gekozen Gmail-folders per mailbox | `112-mail-folders-sync.sql` | schrijft `mail/gmail/index.mjs:420-422` |
| `mail_bak` | Per actor en gesprek: bak, urgent, bron (`mens`, `regel`, `ai`), reden, `klaar_versie` | `110-mail-bakken.sql` | schrijft `mail/bakken.mjs:35`, `mail/bakken.mjs:74`, `mail/regels.mjs:128-132`, `mail/werklijst.mjs:465`, `mail/werklijst.mjs:701` |
| `mail_bak_correcties` | Elke klik van de mens op een bak, alleen toevoegen | `110-mail-bakken.sql` | schrijft `mail/bakken.mjs:38`, `mail/werklijst.mjs:639`, `mail/werklijst.mjs:698` |
| `mail_afzender_regels` | De vaste afzenderregel per actor | `110-mail-bakken.sql` | schrijft `mail/bakken.mjs:43`, `mail/bakken.mjs:49` |
| `mail_regel_stand` | De uitkomst van de vaste regels per gesprek en versie | `111-mail-regels.sql` | schrijft `mail/regels.mjs:134`, wist `mail/gmail/index.mjs:353` |
| `mail_filter` | De uitkomst van het mailfilter per gesprek en versie | `1360-mail-filter.sql` | schrijft `mail/filter.mjs:44` |
| `mail_regel` | De regeltabel: voorwaarden, uitkomst, stand, volgorde | `1041-mail-regeltabel.sql` | schrijft `mail/regeltabel.mjs:115`, `mail/regeltabel.mjs:124`, `mail/regeltabel.mjs:136`, `mail/regeltabel.mjs:143` |
| `mail_regel_treffer` | Treffers van een regel | `1041-mail-regeltabel.sql` | leest `mail/regeltabel.mjs:92-96` (geschreven in `mail/weging.mjs`, andere module) |
| `mail_board_routes` | De eigen baan per actor en gesprek | `103-mail-integraties-bord.sql` | schrijft `mail/mail-board.mjs:66` |
| `mail_archief_ops` | Elke archiefopdracht naar Gmail met uitkomst | `115-mail-archiveren.sql` | schrijft `mail/routes.mjs:445`, `mail/routes.mjs:450` |
| `work_items`, `thread_work_links`, `outbox` | Persoonlijke taken uit het pakket en hun koppeling | `101-mail-basis.sql` | schrijft `mail/domain.mjs:110-116`, `mail/domain.mjs:134`, `mail/domain.mjs:179` |
| `operations` | De idempotentie per actor en sleutel | `101-mail-basis.sql` | schrijft `mail/domain.mjs:42-50` |
| `audit_events` | De audit van het mailpakket, alleen toevoegen (`migraties/105-mail-v1.sql:58`) | `101-mail-basis.sql` | schrijft `mail/routes.mjs:579`, `mail/routes.mjs:592`, `mail/domain.mjs:35-38`, `mail/gmail/index.mjs:17`, `gmail.mjs:78` |
| `mail_thread_projects` | Het project bij een gesprek, met bron | `107-mail-werk-en-uren.sql` | schrijft `mail/werk.mjs:97-101` |
| `mail_thread_linear` | Het ticket of Linear-issue bij een gesprek | `107-mail-werk-en-uren.sql` | schrijft `mail/werk.mjs:153-157` |
| `mail_time_entries` | Uur bij een gesprek | `107-mail-werk-en-uren.sql` | schrijft `mail/werk.mjs:119` |
| `mail_werkitem` | Een werkitem van de werklijst: soort, versie, stand, doel, bron | `122-mail-werkitem.sql` | schrijft `mail/werklijst.mjs:480`, `mail/werklijst.mjs:608`, `mail/werklijst.mjs:633`, `mail/werklijst.mjs:671`, `mail/werklijst.mjs:694` (ook door de weging, andere module) |
| `push_toestel` | Een aangemeld toestel voor push | `117-push-vraag.sql` | schrijft `mail/routes.mjs:641`, `mail/routes.mjs:648` |
| `support_bericht` | Een bericht uit de supportmailbox, alleen voor Service | `1126-support-alleen-inname.sql` | schrijft `mail/gmail/index.mjs:193-195` |
| `mail_signatures` | Handtekeningen per eigenaar en mailbox | `106-mail-concepten.sql` | schrijft `gmail.mjs:69`, `gmail.mjs:74` (verder in `mail/concepten.mjs`, andere module) |

## Tabellen van andere modules die deze module leest of schrijft

| Tabel | Wat de module ermee doet | Vindplaats |
|---|---|---|
| `mail_weging` | Leest de AI-weging (bak, urgent, vraag, privé, soort) | `mail/routes.mjs:193`, `mail/routes.mjs:254`, `mail/werklijst.mjs:81` |
| `mail_concept_opdracht` | Leest de stand van een AI-opdracht; schrijft via `vraagConcept` | `mail/routes.mjs:194-195`, `mail/werklijst.mjs:91-95` |
| `mail_drafts` | Leest verse concepten; wist via `concepten.weg` | `mail/routes.mjs:195`, `mail/werklijst.mjs:190-192`, `mail/werklijst.mjs:518` |
| `mail_actie`, `mail_actie_beleid` | Leest acties op de kaart; plant een todo; zet het potlood op `zelf_gepland` | `mail/routes.mjs:196-197`, `mail/werklijst.mjs:585`, `mail/werklijst.mjs:298`, `mail/werklijst.mjs:372` |
| `mail_samenvatting` | Leest de samenvatting op kaart en bericht | `mail/routes.mjs:183`, `mail/routes.mjs:346` |
| `mail_weging_dag`, `mail_afzender_schaduw`, `keten_mail` | Leest tellingen en de ketenkoppeling | `mail/werklijst.mjs:348`, `mail/werklijst.mjs:351`, `mail/regeltabel.mjs:99-106` |
| `uur` | Schrijft een urenregel vanuit een gesprek | `mail/werk.mjs:116` |
| `notitie` | Schrijft en verwijdert een notitie vanuit de werklijst | `mail/werklijst.mjs:600`, `mail/werklijst.mjs:664` |
| `audit_event` | De audit van het portaal via `audit` uit `hulp.mjs` | `hulp.mjs:18-19`, `mail/werk.mjs:104`, `mail/regeltabel.mjs:118`, `mail/werklijst.mjs:602` |
| `project`, `klant`, `externe_ref`, `taak`, `gebruiker`, `werkitem`, `klant_document`, `feature_flag` | Leest stamdata, tickets, rapporten en vlaggen | `mail/werk.mjs:71-80`, `mail/routes.mjs:478-485`, `mail/routes.mjs:844` |

## Eenheden en vaste afspraken

- Id's van mail zijn uuid's; een id uit een verzoek wordt gekeurd met `uuid` (`mail/domain.mjs:8-11`). Id's van Gmail blijven tekst en worden nooit een getal (`mail/gmail/client.mjs:15-22`).
- `content_version` telt alleen inkomende berichten (`mail/domain.mjs:212-217`); Klaar, beoordelen en werkitems hangen aan die versie.
- Tijden zijn `timestamptz`; dagen worden in Amsterdamse tijd bepaald (`mail/mail-board.mjs:4-7`, `mail/werklijst.mjs:108`).
- Adressen staan als jsonb `{ name, email }` met kleine letters (`mail/gmail/normalize.mjs:10-34`).
- Tokens en de PKCE-verifier staan versleuteld met AES-256-GCM en een context (`mail/gmail/crypto.mjs:4-25`); de sleutel `uren-mail-sleutel` staat buiten de database (`mail/gmail-dienst.mjs:7-9`).
