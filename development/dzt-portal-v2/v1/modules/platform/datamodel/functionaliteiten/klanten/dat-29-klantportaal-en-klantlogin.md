# DAT-29 Klantportaal en de login van klanten

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Wie van een klant bij het klantportaal mag, de eigen login met herstelcodes, passkeys, codes per mail en toestellen, de mail aan klanten en de login als uitgever voor andere apps.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1189-klantportaal.sql`, `migraties/1213-klant-login.sql`, `migraties/1214-klant-herstel-passkey.sql`, `migraties/1215-login-apps.sql`, `migraties/1240-klantlogin-mail.sql`.
- **Regels:**
  - De app-rol krijgt op alle tabellen van deze groep eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1189-klantportaal.sql:76`, `migraties/1213-klant-login.sql:26`, `migraties/1214-klant-herstel-passkey.sql:29`, `migraties/1215-login-apps.sql:30`, `migraties/1240-klantlogin-mail.sql:51`).
  - Migratie 1189 voegt de rol `klant` toe aan de lijst van rollen van `gebruiker` (`migraties/1189-klantportaal.sql:9-10`).
- **Gegevens:** 10 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: care, klantportaal, scripts, webofferte, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `klant_toegang` | `migraties/1189-klantportaal.sql:21` | `gebruiker_id`, `klant_id`, `door`, `sinds` | lezen, toevoegen, wissen |
| `klant_login` | `migraties/1213-klant-login.sql:6` | `gebruiker_id`, `wachtwoord`, `totp_geheim`, `totp_stap`, `uitnodiging`, `uitnodiging_tot`, `totp_nieuw`, `mislukt`, `slot_tot`, `gewijzigd` | lezen, toevoegen, wijzigen |
| `klant_herstelcode` | `migraties/1214-klant-herstel-passkey.sql:9` | `gebruiker_id`, `hash`, `gebruikt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant_passkey` | `migraties/1214-klant-herstel-passkey.sql:16` | `id`, `gebruiker_id`, `alg`, `jwk`, `teller`, `naam`, `gemaakt`, `laatst` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant_mailcode` | `migraties/1240-klantlogin-mail.sql:19` | `gebruiker_id`, `doel`, `hash`, `tot`, `pogingen` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant_toestel` | `migraties/1240-klantlogin-mail.sql:28` | `hash`, `gebruiker_id`, `gemaakt`, `tot` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant_mail` | `migraties/1240-klantlogin-mail.sql:36` | `id`, `gebruiker_id`, `soort`, `stand`, `reden`, `gemaakt` | lezen, toevoegen, wijzigen |
| `login_app` | `migraties/1215-login-apps.sql:8` | `id`, `naam`, `terug`, `actief` | lezen |
| `login_app_toegang` | `migraties/1215-login-apps.sql:14` | `app_id`, `gebruiker_id`, `gemaakt` | lezen, toevoegen, wissen |
| `login_sleutel` | `migraties/1215-login-apps.sql:20` | `kid`, `publiek`, `prive`, `gemaakt` | lezen, toevoegen |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1189-klantportaal.sql` | `migraties/1189-klantportaal.sql:1` |
| migratie `1213-klant-login.sql` | `migraties/1213-klant-login.sql:1` |
| migratie `1214-klant-herstel-passkey.sql` | `migraties/1214-klant-herstel-passkey.sql:1` |
| migratie `1215-login-apps.sql` | `migraties/1215-login-apps.sql:1` |
| migratie `1240-klantlogin-mail.sql` | `migraties/1240-klantlogin-mail.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
