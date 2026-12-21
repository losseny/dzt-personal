# Chat en teambord: gegevens

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `chat_gesprek` | Een gesprek: `naam` (leeg = met één collega), `gemaakt`, `laatste`, `koppelbaar_door`, `koppelbaar_sinds` | `migraties/1081-chat.sql:5-10`; kolommen en CHECK `chat_koppelbaar_groep` in `migraties/1436-chat-koppelbaar.sql:6-9` | `chat/routes.mjs` (lezen en schrijven), `teambord/routes.mjs:168-169` (lezen), de trigger (`laatste`), `scripts/proef.mjs:966-967` |
| `chat_lid` | Wie in een gesprek zit, met `gelezen_tot` (id van het laatst gelezen bericht) | `migraties/1081-chat.sql:11-17` | `chat/routes.mjs`, `teambord/routes.mjs:168-170`, `teambord/routes.mjs:225`, de trigger |
| `chat_bericht` | Een bericht: gesprek, `door`, `tekst` (1 tot 4000 tekens), `gemaakt`, `ouder_id` (draadje) | `migraties/1081-chat.sql:18-26`; `ouder_id` in `migraties/1439-chat-slack.sql:7-8` | `chat/routes.mjs`, `teambord/routes.mjs:168`, `teambord/routes.mjs:225` |
| `chat_reactie` | Een reactie: bericht, gebruiker, emoji uit een vaste set, `gemaakt`; sleutel bericht, gebruiker en emoji | `migraties/1439-chat-slack.sql:10-16` | `chat/routes.mjs:85-88`, `chat/routes.mjs:282-283` |
| `scherm_sessie` | Logboek van scherm delen: gesprek, `door`, `kijker`, `gemaakt`, `gestart`, `gestopt`, `uitkomst` (`open`, `gestart`, `gestopt`, `verlopen`) | `migraties/1346-scherm-delen.sql:5-15` | `chat/routes.mjs:55-58`, `chat/routes.mjs:111`, `chat/routes.mjs:125-155` |
| `teambord_modus` | De modus van nu per persoon: `modus` (`focus`, `gesprek`, `onderweg`, `afwezig`), `van`, `tot`, `bron` (`zelf` of `agenda`), `dringend` (ids van afzenders); één rij per persoon | `migraties/1380-teambord-modus.sql:6-14` | `teambord/routes.mjs` (lezen, schrijven, wissen), `werk/escalatie.mjs:77` (lezen), `scripts/proef.mjs:160` |
| `inbox` | Regels van soort `chat` en `genoemd` met sleutels `chat:<gesprek>`, `chatnoem:<gesprek>:<bericht>`, `chatkoppel:<gesprek>:…` | `1080-inbox.sql`; soort `chat` in `migraties/1081-chat.sql:29` | geschreven door de trigger (`migraties/1207-chat-noemen.sql:6-21`) en `chat/routes.mjs:223-226`; op gelezen gezet door `chat/routes.mjs:264-265` (module `zoeken-en-inbox` is eigenaar) |
| `gebruiker` | Naam, e-mail, rol, `actief` voor `TEAM`, de kring en de namen in de antwoorden | `001-basis.sql` | gelezen door `chat/routes.mjs`, `teambord/routes.mjs`, `teambord/schakelaar.mjs` |
| `feature_flag` | De vlaggen van [flags en instellingen](flags-en-instellingen.md) | `006-koppelingen-en-flags.sql` | via `vlag` (`hulp.mjs:33`); `teambord/routes.mjs:110`; geschreven door `teambord/schakelaar.mjs:13-17` |
| `push_toestel`, `app_users` | Werktoestellen voor de push van Dringend en de samenvatting; `verlopen` wordt gezet | `117-push-vraag.sql`, `101-mail-basis.sql` | `teambord/routes.mjs:139-146`, `teambord/routes.mjs:229-235` |
| `timer` | De lopende timer per persoon, voor "bezig met" | `009-uren-week.sql` | gelezen door `teambord/routes.mjs:166` (module Uren is eigenaar) |
| `project`, `klant` | Projecten voor "bezig met" en de Morning sync | `001-basis.sql` | gelezen door `teambord/routes.mjs:166`, `teambord/routes.mjs:187-189` |
| `todo` | Alleen het aantal eigen to-do's van de eigenaar in de Morning sync | `1210-todo.sql` | gelezen door `teambord/routes.mjs:191-194` |
| `audit_event` | De audit-acties van [regels en grenzen](regels-en-grenzen.md) | (niet nagezocht) | via `audit` (`hulp.mjs:18-20`) |

Rechten voor de rol `dzt_uren`: `SELECT`, `INSERT`, `UPDATE`, `DELETE` op `chat_gesprek`, `chat_lid`, `chat_bericht` (`migraties/1081-chat.sql:44-47`);
`SELECT`, `INSERT`, `DELETE` op `chat_reactie` (`migraties/1439-chat-slack.sql:18-20`); `SELECT`, `INSERT`, `UPDATE` op `scherm_sessie`, zonder `DELETE`
(`migraties/1346-scherm-delen.sql:21-24`); alle vier op `teambord_modus` (`migraties/1380-teambord-modus.sql:22-24`). `1436-chat-koppelbaar.sql` geeft geen rechten
(alleen nieuwe kolommen).

Afspraken en eenheden:

- Ids van berichten zijn `bigserial`; de routes nemen ze als tekst van 1 tot 15 cijfers aan en geven ze als tekst terug (`chat/routes.mjs:194-195`, `chat/routes.mjs:300`).
- Tijden van het teambord in de antwoorden zijn `HH:MM` in `Europe/Amsterdam`, datums `JJJJ-MM-DD` (`teambord/routes.mjs:33-34`).
- `gelezen_tot` is een bericht-id, geen tijd (`migraties/1081-chat.sql:14`).
- Een gesprek met één collega herken je aan `naam IS NULL` en precies twee leden (`chat/routes.mjs:51-52`).
- Bewaren: berichten een jaar (CHT-12); `teambord_modus` alleen zolang de modus loopt (CHT-24); `scherm_sessie` en `chat_gesprek` zonder termijn in de code.
