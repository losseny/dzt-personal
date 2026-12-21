# Geheimen en koppelingen: koppelingen

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

**Wie de store gebruikt.** Deze bestanden importeren `geheimen.mjs` (zoeken op de importregel; de inhoud is niet gelezen): `agenda.mjs`, `ai-route.mjs`, `backup.mjs`, `db.mjs`, `gmail.mjs`, `harvest.mjs`, `herstelproef.mjs`, `learning/kennis.mjs`, `mail/todo-db.mjs`, `mail/verstuur.mjs`, `mail/verwijder.mjs`, `mcp-http.mjs`, `notion-archief/archiveer.mjs`, `notion-notities.mjs`, `server.mjs`, `setup.mjs`, `vertrekadres.mjs`, `wachter.mjs`, `werk/escalatie.mjs`, `werk/projectdoc.mjs`, `wispr/lezer.mjs` en in `scripts/`: `harvest-afkoppelen.mjs`, `idee.mjs`, `intake-droogloop.mjs`, `ketens.mjs`, `klantmail.mjs`, `mail-tekstherstel.mjs`, `mail.mjs`, `marketing.mjs`, `meldingen.mjs`, `opvolgen.mjs`, `sales-import.mjs`, `sleutel-mcp.mjs`, `triage.mjs`, `webaanvraag.mjs`, `werk.mjs`. De module waar elk bestand bij hoort staat in [de indeling](../../../aanpak/indeling.md).

**Wie `koppeling.mjs` gebruikt.**

- `normaliseer`: `uren.mjs:10` (uren), `sales.mjs:27` (offertes), `stemnotitie/kern.mjs:12` (verslag-en-opnames), `dag/kern.mjs:6`, `dag/routes.mjs:19`, `dag/reis.mjs:15` (vandaag-en-dag), `klanten/kern.mjs:9` (klanten).
- `leesNotionBron`: `klanten/routes.mjs:57` (klanten), `mail/koppelregel.mjs:71` (mail-naar-werk), `ketens/routes.mjs:30`, `ketens/schrijf.mjs:52` (regels-en-ketens), `werk/spiegel.mjs:225` (onder `werk/`).
- `NOTION_BRONNEN`: `server.mjs:35`, `notion-notities.mjs:14` (notities), `salesdb/import.mjs:12`, `salesdb/kansen.mjs:16` (kansen), `werk/projecten.mjs:15`, `werk/projecttaken.mjs:15`, `werk/spiegel.mjs:10` (onder `werk/`), `rinkel/routes.mjs:10` (rinkel), `klanten/kern.mjs:9`, `klanten/routes.mjs:17` (klanten) en toetsen van die modules.
- De tabel `externe_ref` wordt door meer modules gelezen en geschreven; `externe_bron` wordt gelezen door `dag/voorbereiding.mjs:238` (vandaag-en-dag) en `kantoor/vraag.mjs:122` (zie [gegevens](gegevens.md)).

**Wat `koppeling.mjs` van andere modules gebruikt.** `crmAan`, `isCrmBron` en `leesCrm` uit `klanten/crm-db.mjs` (klanten; `koppeling.mjs:14`); `audit`, `eis`, `isId` en `mag` uit `hulp.mjs` (server; `koppeling.mjs:13`); de tabellen `klant`, `project` en `deal`.

**Wie `drive.mjs` gebruikt.**

- `toegang`: `agenda.mjs:50` (vandaag-en-dag), `gmail.mjs:126` (mail-kern), `mail/verstuur.mjs:29`, `mail/verwijder.mjs:28` (mail), `backup.mjs:190`, `herstelproef.mjs:128` (uitrol-en-bewaking), `marketing/routes.mjs:16` (marketing-en-content), `amex/amex.mjs:470` (bank-en-amex), `voortgang/routes.mjs:31` (project-uitvoering), `server.mjs:215` voor de documentatiemap (project-documenten).
- `meldAan`: `agenda.mjs:257` (vandaag-en-dag) en de vier Drive-scripts van deze module.
- `zorgVoorMap` en `upload`: `backup.mjs:100`, `backup.mjs:192` (uitrol-en-bewaking), `idee/routes.mjs:87-95` (verslag-en-opnames), `mail/projectbijlage.mjs:59-61` via `server.mjs:1891` (mail-naar-werk).
- `ruimOp`, `ruimCodeOp`: `backup.mjs:196`, `backup.mjs:225`. `haalNieuwste`: `herstelproef.mjs:133`. `lijstMetPad`: `marketing/routes.mjs:16`. `GEHEIM`: `scripts/idee.mjs:10`.

**Achtergrondtaken van andere modules die deze module raken.** `mail-projectbijlage` geeft `toegang`, `zorgVoorMap` en `upload` door (`server.mjs:1889-1893`); `document-kopie` vraagt een token met het leesgeheim (`server.mjs:1945`); `webaanvraag` gebruikt `heeftGeheim` en `leesGeheim` (`server.mjs:2215`); `content` leest het geheim `openai` (`server.mjs:2312`). Bij de start leest de server een reeks geheimen (`server.mjs:1716-1761`).

**Wie het geheim van `scripts/sleutel-mcp.mjs` gebruikt.** De server leest `mcp-agent` bij de start en geeft het aan `maakWie` voor de herkenning van het agent-account (`server.mjs:1752`, `server.mjs:1767`, `server.mjs:418-424`); `mcp-http.mjs` (assistent-en-gesprek) leest het bij de start en stuurt het mee in de kop `x-dzt-agent` (`mcp-http.mjs:76-80`). De melding van het script verwijst naar de schakelaar Actief van "Claude (agent)" in Beheer (`scripts/sleutel-mcp.mjs:13`); dat scherm is niet gelezen.

**Wat de sleutelscripts van andere modules gebruiken.** `LEES_GEHEIM` uit `documenten/routes.mjs:18`, `DRIVE_GEHEIM` uit `amex/amex.mjs:331`, `GEHEIM` uit `docmap/docmap.mjs:18`, `SLEUTEL` uit `notion-notities.mjs:18`, `ROUTES_GEHEIM` en `echteRoute` uit `vertrekadres.mjs:16`.

**Schermen.**

- Het tabblad Koppelingen toont onder de eigen lijst een kaart van de module notities (`notionKopieKaart`, `app.js:3179`).
- De klantkaart (module klanten) stuurt `POST /api/koppelingen` voor een klant en voor een project (`app.js:8903-8905`, `app.js:8940`, `app.js:9082`).
- De schermen van Sales vragen `GET /api/notiondeals` op (`sales/schermen.js:296`, `sales/schermen.js:378`, `sales/schermen.js:643`; module offertes).
- Het tabblad hangt in het scherm Instellingen van Command (`app.js:3125-3135`).

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Notion (`api.notion.com`) | een leesvraag per bron met de sleutel in de kop; in het script voor notities een vraag naar de eigen gebruiker | pagina's met id, titel en eigenschappen | `koppeling.mjs:48-51`, `sleutel-notion-schrijven.mjs:20` |
| Google-aanmelding (`accounts.google.com`, `oauth2.googleapis.com`) | Client-ID, scope, PKCE en `state`; daarna de code of het refresh-token met het Client-secret | een refresh-token of een toegangstoken | `drive.mjs:43-44`, `drive.mjs:50-51`, `drive.mjs:69-70` |
| Google Drive (`www.googleapis.com`) | zoekvragen op mappen en bestanden, nieuwe mappen, uploads, `trashed: true`, het ophalen van een bestand | id's, lijsten, de inhoud van een bestand | `drive.mjs:94-97`, `drive.mjs:108`, `drive.mjs:116-123`, `drive.mjs:138`, `drive.mjs:183`, `drive.mjs:202` |
| Harvest (`api.harvestapp.com`) | één proefvraag met token en account-id | de status | `sleutel-harvest.mjs:19-21` |
| OpenAI (`api.openai.com`) | één proefvraag naar een model met de sleutel | de status | `sleutel-openai.mjs:12` |
| Google Routes | één proefroute via `echteRoute` | meters | `sleutel-routes.mjs:19` (de aanvraag zelf staat in `vertrekadres.mjs`, niet gelezen) |
| Windows (`powershell.exe`, DPAPI) | de waarde of de versleutelde tekst via stdin | de versleutelde tekst of de waarde via stdout | `geheimen.mjs:24-36` |
| De browser op de server | de link van Google via `cmd /c start` | de code op `127.0.0.1` | `drive.mjs:32-46` |

## Claude (MCP)

Geen MCP-tool van deze module: in de dertien bronbestanden staat geen tooldefinitie `[gecontroleerd]` en zoeken op `koppelingen`, `notiondeals`, `/api/koppelen` en `geheim` in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) gaf niets.
