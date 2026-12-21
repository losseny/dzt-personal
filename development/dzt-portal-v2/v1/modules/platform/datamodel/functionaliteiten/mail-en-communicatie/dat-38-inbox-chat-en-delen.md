# DAT-38 Inbox, chat, eigen todo, delen en bellen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De inbox per persoon, de chat van het team met reacties en scherm delen, de eigen todolijst, wat uit WhatsApp is gedeeld en wie er belt.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1080-inbox.sql`, `migraties/1081-chat.sql`, `migraties/1082-rinkel.sql`, `migraties/1130-eigen-todo.sql`, `migraties/1152-deel.sql`, `migraties/1346-scherm-delen.sql`, `migraties/1439-chat-slack.sql`. Later gewijzigd met ALTER TABLE in `migraties/1105-inbox-breed.sql:6`, `migraties/1160-marketing.sql:71`, `migraties/1161-feedback-inbox.sql:5`, `migraties/1168-service-los.sql:29`, `migraties/1195-inbox-weg.sql:4`, `migraties/1225-webaanvraag.sql:26`, `migraties/1260-ontvangst.sql:42`, `migraties/1293-werknemers.sql:47`, `migraties/1390-support-escalatie.sql:37`, `migraties/1436-chat-koppelbaar.sql:6`, `migraties/1445-securitybot-melding.sql:22`, `migraties/1470-licenties-overzicht.sql:23`, `migraties/1550-verlof.sql:47`, `migraties/1650-autovacuum-drukke-tabellen.sql:13` (per bestand de eerste regel).
- **Regels:**
  - De inbox wordt gevuld door triggers in de database, zodat elke schrijver meedoet (`migraties/1080-inbox.sql:1-3`). Eén gebeurtenis geeft per persoon hooguit één regel: `(gebruiker_id, sleutel)` is uniek (`migraties/1080-inbox.sql:13-16`).
  - De functie `inbox_meld` meldt nooit aan degene die de wijziging deed, alleen aan een actief account en niet aan de rol `agent` (`migraties/1080-inbox.sql:25-29`). Hij is later vervangen (`migraties/1222-mijn-gesprek.sql:19`).
  - Wie de wijziging deed leest de database uit de instelling `dzt.ik` (`migraties/1080-inbox.sql:21`). De code zet die per transactie op drie plekken (`server.mjs:1152`, `urenmcp/mcp.mjs:138`, `webofferte/webofferte.mjs:369`).
  - Een `@voornaam` in een tekst wordt herkend aan de voornaam van een actief account (`migraties/1080-inbox.sql:32-34`; vervangen in `migraties/1224-noemen-begin.sql:5`).
  - De soorten en apps van een inboxregel zijn een CHECK die latere migraties aanvullen door de bestaande definitie uit de catalogus te lezen en uit te breiden (`migraties/1293-werknemers.sql:44-52`; het commentaar noemt ook 1260).
  - Een nieuw chatbericht geeft een regel in de inbox (`migraties/1081-chat.sql:30-42`; vervangen in `migraties/1207-chat-noemen.sql:6`).
  - Code van andere modules roept `inbox_meld` rechtstreeks aan, bijvoorbeeld `chat/routes.mjs:223`, `werk/escalatie.mjs:138` en `ontvangst/ontvangst.mjs:129`.
  - De app-rol kan `rinkel_sleutel` en `deel_toestel` alleen lezen (`migraties/1082-rinkel.sql:21`, `migraties/1152-deel.sql:27`).
  - `inbox` heeft een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:13`).
- **Gegevens:** 11 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: chat, deel, eigentodo, inbox, licentie, rinkel, scripts, teambord, verlof, webaanvraag, werk, werknemers.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1080-inbox.sql:1-50` en `:92-100`; `migraties/1293-werknemers.sql:42-53`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `inbox` | `migraties/1080-inbox.sql:5` | `id`, `gebruiker_id`, `soort`, `titel`, `door`, `app`, `pad`, `sleutel`, `gemaakt`, `gelezen` | alles (lezen, toevoegen, wijzigen, wissen) |
| `chat_gesprek` | `migraties/1081-chat.sql:5` | `id`, `naam`, `gemaakt`, `laatste` | alles (lezen, toevoegen, wijzigen, wissen) |
| `chat_lid` | `migraties/1081-chat.sql:11` | `gesprek_id`, `gebruiker_id`, `gelezen_tot` | alles (lezen, toevoegen, wijzigen, wissen) |
| `chat_bericht` | `migraties/1081-chat.sql:18` | `id`, `gesprek_id`, `door`, `tekst`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `chat_reactie` | `migraties/1439-chat-slack.sql:10` | `bericht_id`, `gebruiker_id`, `emoji`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `scherm_sessie` | `migraties/1346-scherm-delen.sql:5` | `id`, `gesprek_id`, `door`, `kijker`, `gemaakt`, `gestart`, `gestopt`, `uitkomst` | alles (lezen, toevoegen, wijzigen, wissen) |
| `eigen_todo` | `migraties/1130-eigen-todo.sql:4` | `id`, `gebruiker_id`, `tekst`, `deadline`, `af_op`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `deel_toestel` | `migraties/1152-deel.sql:5` | `id`, `label`, `hash`, `actief` | lezen |
| `deelbericht` | `migraties/1152-deel.sql:11` | `id`, `tekst`, `gemaakt`, `status`, `bezig_op`, `voorstel`, `werkitem_id`, `fout_code` | lezen, toevoegen, wijzigen |
| `rinkel_sleutel` | `migraties/1082-rinkel.sql:4` | `id`, `label`, `hash`, `actief` | lezen |
| `rinkel_gesprek` | `migraties/1082-rinkel.sql:11` | `id`, `klant_id`, `contact`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `chat_bericht_inbox` | `chat_bericht` | AFTER INSERT | `chat_bericht_inbox` | `migraties/1081-chat.sql:42` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `chat_bericht_inbox` (elke definitie; de laatste geldt) | `migraties/1081-chat.sql:30`, `migraties/1207-chat-noemen.sql:6` |
| migratie `1080-inbox.sql` | `migraties/1080-inbox.sql:1` |
| migratie `1081-chat.sql` | `migraties/1081-chat.sql:1` |
| migratie `1082-rinkel.sql` | `migraties/1082-rinkel.sql:1` |
| migratie `1130-eigen-todo.sql` | `migraties/1130-eigen-todo.sql:1` |
| migratie `1152-deel.sql` | `migraties/1152-deel.sql:1` |
| migratie `1346-scherm-delen.sql` | `migraties/1346-scherm-delen.sql:1` |
| migratie `1439-chat-slack.sql` | `migraties/1439-chat-slack.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
