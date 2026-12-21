# DAT-39 Kantoor en assistent

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De tabellen van het Kantoor (berichten, wat openstaat, tellers, lessen, rechten per actie), van Open (rust, kern), de tips van de board, Vraag DZT, de denktank, de gespreksnotities, de regels met hun treffers, de documenten bij een meeting en de idee-recorder.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/201-kantoor.sql`, `migraties/202-kantoor-les.sql`, `migraties/207-open.sql`, `migraties/208-open-rust.sql`, `migraties/301-ketens.sql`, `migraties/616-board-tips.sql`, `migraties/901-denktank.sql`, `migraties/951-scherm.sql`, `migraties/971-idee.sql`, `migraties/1016-vraag.sql`, `migraties/1042-regels.sql`, `migraties/1230-open-kern.sql`, `migraties/1286-meeting-klaar.sql`, `migraties/1344-vraagdzt.sql`. Later gewijzigd met ALTER TABLE in `migraties/204-kantoor-over.sql:3`, `migraties/206-kantoor-onderzoek.sql:3`, `migraties/507-kantoor-offerte.sql:5`, `migraties/508-kantoor-afgehandeld.sql:4`, `migraties/509-kantoor-prijsaanvraag.sql:5`, `migraties/510-offertedossier.sql:33`, `migraties/514-kantoor-prive.sql:3`, `migraties/515-kantoor-meeting.sql:3`, `migraties/606-offertewijziging.sql:16`, `migraties/1096-tickets-stil.sql:5`, `migraties/1640-regel-link-https.sql:5` (per bestand de eerste regel).
- **Regels:**
  - `vraag` heeft beveiliging per rij: lezen mag de vrager zelf of de eigenaar; toevoegen en bijwerken alleen de vrager zelf (`migraties/1016-vraag.sql:15-19`). De migratie geeft de app-rol UPDATE op de kolommen `antwoord` en `code` (`migraties/1016-vraag.sql:24`). De standaardrechten uit `migraties/007-rechten-runtime-rol.sql:11` geven daarnaast UPDATE op de hele tabel en die worden in deze migratie niet ingetrokken.
  - De app-rol kan een tip van de board, een rij van de denktank en een gespreksnotitie niet wijzigen of wissen (`migraties/616-board-tips.sql:27`, `migraties/901-denktank.sql:21`, `migraties/951-scherm.sql:25`).
  - De app-rol kan `idee_toestel` alleen lezen (`migraties/971-idee.sql:25`).
  - De app-rol krijgt op `open_kern` eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1230-open-kern.sql:13`).
  - Migratie 951 voegt de rol `agent` toe aan de lijst van rollen van `gebruiker` (`migraties/951-scherm.sql:19-20`).
  - De link van een regeltreffer heeft een CHECK die in migratie 1640 is aangepast (`CLAUDE.md:1897`; de migratie zelf is niet gelezen `[alleen documentatie]`).
- **Gegevens:** 20 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), dag, groei, idee, kantoor, regels, scherm, scripts, vandaag, vraagdzt.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1016-vraag.sql:14-24`; `migraties/951-scherm.sql:1-10`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `kantoor_bericht` | `migraties/201-kantoor.sql:8` | `id`, `gesprek`, `van`, `aan`, `lid`, `tekst`, `actie`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kantoor_open` | `migraties/201-kantoor.sql:21` | `id`, `soort`, `medewerker`, `data`, `gevraagd_op`, `pogingen`, `niet_voor` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kantoor_schrijft` | `migraties/201-kantoor.sql:32` | `medewerker`, `open_id`, `tekst`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kantoor_teller` | `migraties/201-kantoor.sql:40` | `dag`, `aantal` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kantoor_afgewezen` | `migraties/201-kantoor.sql:46` | `melding_id`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kantoor_gemeld` | `migraties/201-kantoor.sql:52` | `soort`, `sleutel`, `versie`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kantoor_les` | `migraties/202-kantoor-les.sql:4` | `id`, `voor`, `tekst`, `bericht_id`, `op`, `weg_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kantoor_recht` | `migraties/301-ketens.sql:4` | `medewerker`, `actie`, `stand`, `gezet_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `linear_stil` | `migraties/207-open.sql:4` | `issue_id`, `soort`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `open_rust` | `migraties/208-open-rust.sql:5` | `zaak`, `tot`, `versie`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `open_kern` | `migraties/1230-open-kern.sql:4` | `thread_id`, `versie`, `tekst`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `board_tip` | `migraties/616-board-tips.sql:4` | `id`, `dag`, `nr`, `titel`, `wat`, `waarom`, `waar`, `bron`, `domein`, `pijler`, `onderwerp`, `status`, `markering`, `todo_id`, `gemaakt`, `gewijzigd` | lezen, toevoegen, wijzigen van een lijst kolommen |
| `vraag` | `migraties/1016-vraag.sql:4` | `id`, `gebruiker_id`, `rol`, `stand`, `vraag`, `antwoord`, `code`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `vraagdzt_vraag` | `migraties/1344-vraagdzt.sql:14` | `id`, `gebruiker_id`, `vraag`, `laag`, `treffers`, `schaduw`, `ms`, `ai_vraag_id`, `duim`, `duim_reden`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `denktank` | `migraties/901-denktank.sql:4` | `id`, `soort`, `stand`, `code`, `aanleiding`, `inhoud`, `antwoord`, `antwoord_op`, `op` | lezen, toevoegen, wijzigen van een lijst kolommen |
| `gespreknotitie` | `migraties/951-scherm.sql:6` | `id`, `gebruiker_id`, `onderwerp`, `besluiten`, `vervolg`, `op` | lezen, toevoegen |
| `regel_treffer` | `migraties/1042-regels.sql:5` | `regel`, `sleutel`, `id`, `titel`, `zin`, `link`, `urgent`, `stand`, `keer`, `eerst_op`, `laatst_op`, `dicht_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `meeting_klaar` | `migraties/1286-meeting-klaar.sql:5` | `meeting_id`, `dag`, `documenten`, `meenemen`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `idee_toestel` | `migraties/971-idee.sql:3` | `id`, `label`, `hash`, `actief` | lezen |
| `idee_opname` | `migraties/971-idee.sql:10` | `id`, `ontvangen_op`, `formaat`, `bytes`, `seconden`, `status`, `pogingen`, `wacht_tot`, `fout`, `audio_id`, `doc_id`, `klaar_op` | alles (lezen, toevoegen, wijzigen, wissen) |

## Beveiliging per rij

| Tabel | Soort | Vindplaats | Regels (naam en handeling) |
|---|---|---|---|
| `vraag` | ENABLE | `migraties/1016-vraag.sql:15` | `lezen` (SELECT, `migraties/1016-vraag.sql:16`); `zelf` (INSERT, `migraties/1016-vraag.sql:17`); `antwoord` (UPDATE, `migraties/1016-vraag.sql:19`) |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `kantoor_bericht_een_onderzoek` | `kantoor_bericht` | `migraties/206-kantoor-onderzoek.sql:4` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `201-kantoor.sql` | `migraties/201-kantoor.sql:1` |
| migratie `202-kantoor-les.sql` | `migraties/202-kantoor-les.sql:1` |
| migratie `207-open.sql` | `migraties/207-open.sql:1` |
| migratie `208-open-rust.sql` | `migraties/208-open-rust.sql:1` |
| migratie `301-ketens.sql` | `migraties/301-ketens.sql:1` |
| migratie `616-board-tips.sql` | `migraties/616-board-tips.sql:1` |
| migratie `901-denktank.sql` | `migraties/901-denktank.sql:1` |
| migratie `951-scherm.sql` | `migraties/951-scherm.sql:1` |
| migratie `971-idee.sql` | `migraties/971-idee.sql:1` |
| migratie `1016-vraag.sql` | `migraties/1016-vraag.sql:1` |
| migratie `1042-regels.sql` | `migraties/1042-regels.sql:1` |
| migratie `1230-open-kern.sql` | `migraties/1230-open-kern.sql:1` |
| de overige migraties van deze groep | zie Routes, functie of taak |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
