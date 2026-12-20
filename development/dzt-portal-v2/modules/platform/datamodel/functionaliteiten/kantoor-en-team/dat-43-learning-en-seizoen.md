# DAT-43 Het schema learning en het seizoen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een eigen schema `learning` met de tabellen van DZT Learning, plus de tabellen en de view van het seizoen met punten.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/961-learning.sql`, `migraties/993-learning-extra.sql`, `migraties/995-dagplan.sql`, `migraties/997-learning-push.sql`, `migraties/1001-learning-vragen.sql`, `migraties/1015-nieuws-doel.sql`, `migraties/1043-learning-stage.sql`, `migraties/1086-seizoen.sql`, `migraties/1087-seizoen-push.sql`. Later gewijzigd met ALTER TABLE in `migraties/984-learning-lead.sql:4`, `migraties/991-stagiair-uren.sql:12`, `migraties/994-stage-vlag.sql:4`, `migraties/999-learning-extra-controle.sql:5`, `migraties/1002-learning-basis.sql:4`, `migraties/1003-learning-basis-stuk.sql:2`, `migraties/1052-learning-stage-tekst.sql:5`, `migraties/1085-learning-per-week.sql:4`, `migraties/1105-inbox-breed.sql:31` (per bestand de eerste regel).
- **Regels:**
  - Het schema is voor PUBLIC dichtgezet (`migraties/961-learning.sql:14-15`).
  - Beveiliging per rij leunt op twee instellingen die de server per transactie zet: `learning.ik` (het id van de gebruiker) en `learning.eigenaar` (`ja` voor de eigenaar) (`migraties/961-learning.sql:24-25`; gezet in `learning/routes.mjs:30`, `learning/stof.mjs:338`, `team/jedag.mjs:197`).
  - Zicht op de rijen van een persoon hebben de persoon zelf, zijn begeleider en de eigenaar (`migraties/961-learning.sql:37-40`). Op `learning.antwoord` en `learning.vraag` mag alleen de persoon zelf, ook de eigenaar niet (`migraties/961-learning.sql:157-160`).
  - De beveiliging staat op ENABLE en niet op FORCE: de eigenaar-rol van de tabellen valt er niet onder, de app-rol wel (`migraties/961-learning.sql:11-12`).
  - Een inlevering voegt alleen de persoon zelf toe met de status `ingeleverd`; beoordelen mag de eigenaar of de begeleider en nooit de persoon zelf (`migraties/961-learning.sql:170-172`).
  - Een profiel zet alleen de eigenaar (`migraties/961-learning.sql:144`).
  - Migratie 961 voegt de rol `stagiair` toe en geeft hem het recht `learning.leren` (`migraties/961-learning.sql:18-22`).
  - Drie functies in het schema draaien als eigenaar (SECURITY DEFINER) en zijn voor PUBLIC dichtgezet: `learning.urenkeurder` (`migraties/991-stagiair-uren.sql:16-18`), `learning.op_stage` (`migraties/992-stage-keurder.sql:3-5`; vervangen in `migraties/994-stage-vlag.sql:5` en `migraties/1312-stage-route-basis.sql:4`) en `learning.dagplan_af` (`migraties/995-dagplan.sql:36-40`).
  - Drie triggers in het schema schrijven in de inbox en draaien als eigenaar (`migraties/1105-inbox-breed.sql:34-70`).
  - De view `seizoen_punt` is vijf keer gedefinieerd (`migraties/1086-seizoen.sql:29`, `migraties/1110-seizoen-learning.sql:4`, `migraties/1137-stagepool.sql:32`, `migraties/1151-projectstap-enige-taak.sql:34`, `migraties/1223-checkin.sql:20`). De app-rol mag hem lezen (`migraties/1086-seizoen.sql:63`).
- **Gegevens:** 18 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), hr, kantoor, learning, scripts, seizoen, team.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/961-learning.sql:1-42` en `:138-185`; `migraties/995-dagplan.sql:36-40`; `migraties/1086-seizoen.sql:59-66`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `learning.profiel` | `migraties/961-learning.sql:28` | `gebruiker_id`, `route`, `begeleider_id`, `start`, `gemaakt` | lezen, toevoegen, wijzigen |
| `learning.stuk` | `migraties/961-learning.sql:43` | `id`, `gebruiker_id`, `onderdeel`, `vorm`, `dag`, `titel`, `kernles`, `tekst`, `bronnen`, `reflectie`, `toepassing`, `herhaal`, `opdracht`, `leestijd`, `gemaakt`, `gelezen_op` | lezen, toevoegen, wijzigen |
| `learning.antwoord` | `migraties/961-learning.sql:66` | `stuk_id`, `gebruiker_id`, `tekst`, `gewijzigd` | lezen, toevoegen, wijzigen |
| `learning.herhaal` | `migraties/961-learning.sql:74` | `stuk_id`, `ronde`, `gebruiker_id`, `uitkomst`, `op` | lezen, toevoegen, wijzigen |
| `learning.inlevering` | `migraties/961-learning.sql:85` | `id`, `stuk_id`, `gebruiker_id`, `sleutel`, `tekst`, `link`, `foto`, `foto_soort`, `status`, `opmerking`, `checklist`, `beoordeeld_door`, `ingeleverd_op`, `beoordeeld_op` | lezen, toevoegen, wijzigen |
| `learning.vraag` | `migraties/961-learning.sql:107` | `id`, `stuk_id`, `gebruiker_id`, `sleutel`, `vraag`, `antwoord`, `code`, `op` | lezen, toevoegen |
| `learning.week0` | `migraties/961-learning.sql:121` | `gebruiker_id`, `onderdeel`, `gelezen_op`, `check_goed`, `akkoord_op` | lezen, toevoegen, wijzigen |
| `learning.onboarding` | `migraties/961-learning.sql:132` | `gebruiker_id`, `punt`, `klaar`, `afgevinkt_door`, `afgevinkt_op` | lezen, toevoegen, wijzigen |
| `learning.extra` | `migraties/993-learning-extra.sql:7` | `opdracht`, `gebruiker_id`, `keurders`, `antwoorden`, `status`, `opmerking`, `opmerkingen`, `beoordeeld_door`, `gewijzigd`, `ingeleverd_op`, `beoordeeld_op` | lezen, toevoegen, wijzigen |
| `learning.dagtaak` | `migraties/995-dagplan.sql:6` | `id`, `gebruiker_id`, `sleutel`, `soort`, `titel`, `dag`, `min`, `door`, `af_op`, `af_min`, `weg_op`, `weg_door` | alles (lezen, toevoegen, wijzigen, wissen) |
| `learning.push_dag` | `migraties/997-learning-push.sql:7` | `gebruiker_id`, `dag`, `stand`, `op` | lezen, toevoegen, wijzigen |
| `learning.stukvragen` | `migraties/1001-learning-vragen.sql:11` | `stuk_id`, `gebruiker_id`, `antwoorden`, `controle`, `ingestuurd_op`, `gewijzigd` | lezen, toevoegen, wijzigen |
| `learning.nieuws` | `migraties/1015-nieuws-doel.sql:8` | `id`, `datum`, `titel`, `tekst`, `rollen`, `link`, `door`, `gemaakt` | lezen, toevoegen |
| `learning.nieuws_gelezen` | `migraties/1015-nieuws-doel.sql:20` | `gebruiker_id`, `nieuws_id`, `wanneer` | lezen, toevoegen |
| `learning.doel` | `migraties/1015-nieuws-doel.sql:30` | `id`, `gebruiker_id`, `periode`, `tekst`, `gezet_door`, `af_op` | lezen, toevoegen, wijzigen |
| `learning.stage` | `migraties/1043-learning-stage.sql:6` | `gebruiker_id`, `punt`, `klaar`, `afgevinkt_op` | lezen, toevoegen, wijzigen |
| `seizoen` | `migraties/1086-seizoen.sql:22` | `kwartaal`, `beloning`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `seizoen_push` | `migraties/1087-seizoen-push.sql:7` | `gebruiker_id`, `week`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `inlevering_inbox` | `learning.inlevering` | AFTER INSERT OR UPDATE OF status | `learning.inlevering_inbox` | `migraties/1105-inbox-breed.sql:46` |
| `extra_inbox` | `learning.extra` | AFTER INSERT OR UPDATE OF status | `learning.extra_inbox` | `migraties/1105-inbox-breed.sql:61` |
| `nieuws_inbox` | `learning.nieuws` | AFTER INSERT | `learning.nieuws_inbox` | `migraties/1105-inbox-breed.sql:70` |

## Beveiliging per rij

| Tabel | Soort | Vindplaats | Regels (naam en handeling) |
|---|---|---|---|
| `learning.profiel` | ENABLE | `migraties/961-learning.sql:142` | `lezen` (SELECT, `migraties/961-learning.sql:143`); `zetten` (ALL, `migraties/961-learning.sql:144`) |
| `learning.stuk` | ENABLE | `migraties/961-learning.sql:163` | `lezen` (SELECT, `migraties/961-learning.sql:164`); `batch` (INSERT, `migraties/961-learning.sql:165`); `gelezen` (UPDATE, `migraties/961-learning.sql:166`) |
| `learning.antwoord` | ENABLE | `migraties/961-learning.sql:158` | `zelf` (ALL, `migraties/961-learning.sql:159`) |
| `learning.herhaal` | ENABLE | `migraties/961-learning.sql:151` | `lezen` (SELECT, `migraties/961-learning.sql:152`); `zelf_nieuw` (INSERT, `migraties/961-learning.sql:153`); `zelf_wijzig` (UPDATE, `migraties/961-learning.sql:154`) |
| `learning.inlevering` | ENABLE | `migraties/961-learning.sql:168` | `lezen` (SELECT, `migraties/961-learning.sql:169`); `inleveren` (INSERT, `migraties/961-learning.sql:170`); `beoordelen` (UPDATE, `migraties/961-learning.sql:171`) |
| `learning.vraag` | ENABLE | `migraties/961-learning.sql:158` | `zelf` (ALL, `migraties/961-learning.sql:159`) |
| `learning.week0` | ENABLE | `migraties/961-learning.sql:151` | `lezen` (SELECT, `migraties/961-learning.sql:152`); `zelf_nieuw` (INSERT, `migraties/961-learning.sql:153`); `zelf_wijzig` (UPDATE, `migraties/961-learning.sql:154`) |
| `learning.onboarding` | ENABLE | `migraties/961-learning.sql:174` | `team` (ALL, `migraties/961-learning.sql:175`) |
| `learning.extra` | ENABLE | `migraties/993-learning-extra.sql:23` | `lezen` (SELECT, `migraties/993-learning-extra.sql:25`); `zelf_nieuw` (INSERT, `migraties/993-learning-extra.sql:27`); `zelf_wijzig` (UPDATE, `migraties/993-learning-extra.sql:28`); `keuren` (UPDATE, `migraties/993-learning-extra.sql:31`) |
| `learning.dagtaak` | ENABLE | `migraties/995-dagplan.sql:25` | `lezen` (SELECT, `migraties/995-dagplan.sql:26`); `zelf_af` (INSERT, `migraties/995-dagplan.sql:27`); `zelf_wijzig` (UPDATE, `migraties/995-dagplan.sql:28`); `zelf_terug` (DELETE, `migraties/995-dagplan.sql:29`); `team_nieuw` (INSERT, `migraties/995-dagplan.sql:30`); `team_weg` (UPDATE, `migraties/995-dagplan.sql:31`) |
| `learning.stukvragen` | ENABLE | `migraties/1001-learning-vragen.sql:20` | `lezen` (SELECT, `migraties/1001-learning-vragen.sql:23`); `zelf_nieuw` (INSERT, `migraties/1001-learning-vragen.sql:24`); `zelf_wijzig` (UPDATE, `migraties/1001-learning-vragen.sql:26`) |
| `learning.nieuws_gelezen` | ENABLE | `migraties/1015-nieuws-doel.sql:26` | `lezen` (SELECT, `migraties/1015-nieuws-doel.sql:27`); `zelf` (INSERT, `migraties/1015-nieuws-doel.sql:28`) |
| `learning.doel` | ENABLE | `migraties/1015-nieuws-doel.sql:39` | `lezen` (SELECT, `migraties/1015-nieuws-doel.sql:40`); `zetten` (INSERT, `migraties/1015-nieuws-doel.sql:41`); `wijzigen` (UPDATE, `migraties/1015-nieuws-doel.sql:43`); `zelf` (UPDATE, `migraties/1015-nieuws-doel.sql:45`) |
| `learning.stage` | ENABLE | `migraties/1043-learning-stage.sql:14` | `lezen` (SELECT, `migraties/1043-learning-stage.sql:15`); `zelf` (ALL, `migraties/1043-learning-stage.sql:16`) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `learning.extra_inbox` (elke definitie; de laatste geldt) | `migraties/1105-inbox-breed.sql:50` |
| functie `learning.inlevering_inbox` (elke definitie; de laatste geldt) | `migraties/1105-inbox-breed.sql:34` |
| functie `learning.nieuws_inbox` (elke definitie; de laatste geldt) | `migraties/1105-inbox-breed.sql:65` |
| migratie `961-learning.sql` | `migraties/961-learning.sql:1` |
| migratie `993-learning-extra.sql` | `migraties/993-learning-extra.sql:1` |
| migratie `995-dagplan.sql` | `migraties/995-dagplan.sql:1` |
| migratie `997-learning-push.sql` | `migraties/997-learning-push.sql:1` |
| migratie `1001-learning-vragen.sql` | `migraties/1001-learning-vragen.sql:1` |
| migratie `1015-nieuws-doel.sql` | `migraties/1015-nieuws-doel.sql:1` |
| migratie `1043-learning-stage.sql` | `migraties/1043-learning-stage.sql:1` |
| migratie `1086-seizoen.sql` | `migraties/1086-seizoen.sql:1` |
| migratie `1087-seizoen-push.sql` | `migraties/1087-seizoen-push.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
