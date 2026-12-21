# NOT-26 Stappen op Ja naar een projecttaak of Kleine to-do's

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een stap op Ja bij een klant met precies één lopend project (of met het project van de notitie) wordt een projecttaak; anders wordt een stap of mail op Ja een todo in Kleine to-do's. Klaar of Nee na Ja zet de todo op Done of Archived.
- **Stand in v1:** aan; geen eigen vlag. Elk uur en direct na een ronde met nieuwe todo's (`server.mjs:2332`, `server.mjs:2346-2350`). Kleine to-do's staat met de vlag `todo.postgres` in PostgreSQL, anders in Notion (`server.mjs:1720-1721`, `mail/todo-db.mjs:4-7`).
- **Wie:** geen gebruiker; de audit van een nieuwe projecttaak staat op naam van de maker van de notitie (`notitie-dossier.mjs:296`).
- **Schermen:** geen scherm; de taak verschijnt in het project (module Projecten) of in Kleine to-do's.
- **Routes, functie of taak:** achtergrondtaak `dossier-notion`, elke 3600e3 ms, soort `regel` (`server.mjs:2346-2350`, `achtergrond.mjs:45`); `dossierNaarNotion` (`notitie-dossier.mjs:273-361`).
- **Regels:**
  - Projecttaak: stappen op `ja` zonder `notion_id` en zonder `taak_op`, hooguit 30; het project is dat van de regel, of zonder project het enige actieve, niet afgeronde project van de klant dat aan `IN_PORTAAL` voldoet (`notitie-dossier.mjs:279-284`, `werk/projecten.mjs:39`). De taak krijgt bron `ai`, status `wacht` als de tekst met "Wachten op" begint, anders `todo` op naam van de oppakker als dat precies één teamlid is (`notitie-dossier.mjs:289-292`, `verslag/verslag.mjs:146`). Eén taak per regel (`ON CONFLICT (dossier_item_id)`); `taak_op` voorkomt een tweede, ook als de taak weg is (`notitie-dossier.mjs:290-295`). Het project krijgt een hogere `row_version`; audit `projectstap.nieuw` (`notitie-dossier.mjs:294-296`). Een fout komt als `taak:<code>` in `notion_fout` (`notitie-dossier.mjs:300`).
  - Todo: stappen en mails op `ja` zonder `notion_id` en zonder `taak_op`, hooguit 30; titel met oppakker en soort, of "Mail aan <wie>: <tekst>"; de markering `dossier:<id>` en een link naar de klant of de notitie (`notitie-dossier.mjs:303-317`).
  - Status terug: Klaar wordt `Done`, Nee wordt `Archived`, daarna teruggelezen; klopt het niet, dan `niet_teruggelezen` (`notitie-dossier.mjs:318-330`).
- **Gegevens:** leest en schrijft `dossier_item`; leest `notitie`, `project`, `klant`; schrijft `projectstap`, `project`; via `maakGesprekTodo` `todo` of Notion; `audit_event`.
- **Toets:** `toets.mjs:2439` (kop: "Elk uur naar Notion"), `toets.mjs:2481-2503`.
- **Zekerheid:** `[gecontroleerd]`; `volgendNr`, `teamlid` en `maakGesprekTodo` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierNaarNotion`, `naarProject` | `notitie-dossier.mjs:273`, `notitie-dossier.mjs:279` |
| de taak `dossier-notion` | `server.mjs:2346` |
