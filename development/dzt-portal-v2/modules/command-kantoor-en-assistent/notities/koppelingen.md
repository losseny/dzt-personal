# Notities: koppelingen

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Andere modules**

- Uren (`uren.mjs`): de projectherkenning `projectUitTitel` (`notities.mjs:9`, `notities.mjs:63`); omgekeerd gebruikt `uren.mjs` `voorbereidingUuid` (`uren.mjs:11`).
- Projecten (`werk/projecttaken.mjs`, `werk/projecten.mjs`, `werk/projectnotitie.mjs`): `weg` haalt een projecttaak weg bij Nee (`notities.mjs:11`, `notities.mjs:238-239`); `volgendNr` en `IN_PORTAAL` bij een projecttaak uit een dossierstap (`notitie-dossier.mjs:31-32`, `notitie-dossier.mjs:289`); een notitie met een `projectnotitie` slaan de rondes over (`notitie-dossier.mjs:233`, `notitie-ai.mjs:94`); `werk/projectnotitie.mjs:106` schrijft zelf in `notitie`.
- Offertes (`producten.mjs`): `fotoType` keurt de foto (`notities.mjs:12`, `notities.mjs:153`). `foto_verklein.py` uit de bronnen van deze module wordt alleen door `producten.mjs:218` aangeroepen.
- Mail naar werk (`mail/notion-todo.mjs`, `mail/todo-db.mjs`): `maakGesprekTodo` schrijft todo's in Kleine to-do's (`notitie-ai.mjs:15`, `notitie-ai.mjs:73`, `notitie-dossier.mjs:27`, `notitie-dossier.mjs:310`); `maakTodoNotion` kiest PostgreSQL of Notion (`server.mjs:1721`).
- Mail weging en concepten (`mail/concepten.mjs`) en Mail kern (`mail/gmail-dienst.mjs`): een mailvoorstel wordt een concept in `mail_drafts` (`notitie-dossier.mjs:28-29`, `notitie-dossier.mjs:209-213`); het scherm linkt naar Concepten (`app.js:2472`). `mail/werklijst.mjs:600` schrijft zelf een notitie.
- Kantoor hulp (`kantoor/prijsaanvraag.mjs`): `losIn` voor de woordcontrole van een mail aan een derde (`notitie-dossier.mjs:26`, `notitie-dossier.mjs:200`). Kantoor motor (`kantoor/routes.mjs:18`): gebruikt `meetingUuid`.
- Verslag en opnames (`verslag/`, `wispr/`, `stemnotitie/`): `teamlid` uit `verslag/verslag.mjs` (`notitie-dossier.mjs:33`, `notitie-dossier.mjs:292`); het verslag schrijft `notitie_mail` (`verslag/verslag.mjs:195`, `verslag/verslag.mjs:205`); de Wispr-lezer en stemnotities schrijven notities (`wispr/lezer.mjs:139`, `stemnotitie/routes.mjs:111`); de route `POST /api/notities/:id/stem` en de stand in `stem_notitie` horen bij stemnotities (`app.js:2104`, `notities.mjs:122`).
- Vandaag en dag (`dag/routes.mjs`, `vandaag/doorzet.mjs`): schrijven vragen met bron `voorbereiding` (`dag/routes.mjs:49`) en gebruiken `voorbereidingUuid` en `meetingUuid` (`dag/routes.mjs:31`, `vandaag/doorzet.mjs:24`); de ochtendtaak van de meetingvoorbereiding (`server.mjs:1684`). `vraagBeeld` voor de foto staat in `dag/lijst.mjs:111`.
- Achtergrond en AI (`push.mjs`, `achtergrond.mjs`): `stuurPush`, `werkStil`, `commandLink` (`notitie-dossier.mjs:34`); de soort van de taken (`achtergrond.mjs:40`, `achtergrond.mjs:45`).
- Server (`server.mjs`, `hulp.mjs`): `audit`, `eis`, `mag`, `vlag`, `Fout`, `isId` (`notities.mjs:8`); de module per persoon uit (`hulp.mjs:52`); `EIGENAAR` (`server.mjs:316`).
- Geheimen en koppelingen (`geheimen.mjs`, `koppeling.mjs`, `sleutel-notion-schrijven.mjs`): `leesGeheim`, `heeftGeheim` en `NOTION_BRONNEN` (`notion-notities.mjs:12-14`); het sleutelscript (`package.json:80`).
- Klanten en Command (`app.js`): de klantkaart toont het klantdossier, de todo's uit notities en het blok Notities (`app.js:9036-9048`, `app.js:9157`); Voorbereiden leest `/api/klantbriefing/:id` en `/api/klanten/:id` (`app.js:2500`).
- Home (`portaal/portaal.js`): de schermen Notities, Notitie en Voorbereiden in het portaal (`portaal/portaal.js:2211-2422`); Home linkt naar een voorbereidingsnotitie (`portaal/portaal.js:344`, `portaal/portaal.js:709-710`).
- Schil (`dzt-schil.js`): het menu-item Notities alleen voor de eigenaar (`dzt-schil.js:681-682`).
- Zoeken (`zoek/zoek.mjs`): zoekt in notities met dezelfde regel voor privé (`zoek/zoek.mjs:13`); indexen `zoek_notitie` en `zoek_dossier_item` (`migraties/1060-zoeken-accenten.sql:16-19`).
- Andere lezers van `dossier_item`: kantoor, klanten, team, verslag, werk, zoek ([inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md), regel 66); niet gelezen.

**Extern**

- Taalmodel via `vraagClaudeStroom` (dossierronde, `server.mjs:2329`) en `vraagBeeld` (foto, `server.mjs:1768`); erheen gaan titel, tekst, vragen, dossierregels, klant- en projectnaam en de voornamen van het team (`notitie-dossier.mjs:47-69`), of het beeld (`notities.mjs:156`).
- Notion (`api.notion.com`): Kleine to-do's als `todo.postgres` uit staat (`mail/todo-db.mjs:4-7`); de Notion-kopie en de dossierpagina staan in de code maar worden niet aangeroepen (`notion-notities.mjs:16`, `notitie-dossier.mjs:332`).
- Web Push naar de toestellen van de eigenaar (`notitie-dossier.mjs:244`).
- Gmail: niet vanuit deze module; een voorstel gaat pas naar Gmail op een klik in Concepten (`notitie-dossier.mjs:204-205`).

**Claude (MCP)**

- `notities_zoeken` en `notitie_schrijven` in de lokale MCP van de eigenaar (`mcp.mjs:247-268`): lezen via `GET /api/notities` en `GET /api/notities/:id`, schrijven via `POST /api/notities` of met id via `POST /api/notities/:id/aanvullen` (module Assistent en gesprek).
- `notities_zoeken`, `notitie_lezen`, `notitie_schrijven` en `notitie_aanvullen` in de team-MCP achter `mcp.notities` en `notitie.schrijven` (`urenmcp/mcp.mjs:1427-1445`, `urenmcp/mcp.mjs:474-502`, `urenmcp/mcp.mjs:77`): via dezelfde routes (module Uren-MCP).
