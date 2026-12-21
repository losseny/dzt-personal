# Project-documenten: koppelingen

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| Projecten | De projectpagina toont het vak Bestanden (leest `documenten`), het vak Documenten met de link naar de documentatie, de Drive-map en de knop voor de documentatiemap; de telling van apparaten en meldingen komt uit `werk/projecten.mjs`. `drive_map_id` kan ook met de hand via `PUT /api/werkprojecten/:id`. De rol partner (`werk/partner.mjs`) staat daar; de rekenregels van engineering (`werk/engineering.mjs`) horen sinds 21 december 2026 bij deze module | `werk/projecten.mjs:397-398`, `werk/projecten.mjs:415-416`, `werk/projecten.mjs:518`, `werk/scherm.js:2273-2285`, `werk/projectdoc.mjs:10-11`, `werk/projectdoc.mjs:9` |
| Projecten (projectlog en notities) | Een regel in het projectlog kan naar een document wijzen (`document_id`); het blok Notitie onder de documentatie (`notitieBlok`) en de verwerking van notities die `PUT /api/projectdocrij/:id` aanroepen | `werk/projectlog.mjs:50`, `werk/scherm.js:3985`, `werk/scherm.js:4013-4015` |
| Project-uitvoering (oplevering) | `GET /api/projectdocrapport/:id` staat in `oplevering/oplevering.mjs` en gebruikt `installatieVan`, `installatieDeel` en `documentHtml`; het opleverrapport neemt het installatiedeel op | `oplevering/oplevering.mjs:30-31`, `oplevering/oplevering.mjs:183`, `oplevering/oplevering.mjs:321-331` |
| Project-uitvoering (pakbon, inkooporder, voortgang) | Gebruiken `documentHtml`, `esc`, `tellers` en `badge` voor hun eigen PDF; Voortgang leest de plekken | `pakbon/pakbon.mjs:23`, `inkooporder/inkooporder.mjs:22`, `voortgang/voortgang.mjs:10` |
| Klantportaal (Mijn DZT) | Toont de documentatie aan de klant: logins met `voor_klant`, vervangingen (alleen de datum), kabels en de PDF System documentation met `installatieVan` en `rapportHtml` (zonder plekken) | `klantportaal/routes.mjs:23-24`, `klantportaal/routes.mjs:400` |
| Huisstijl | Gebruikt `esc` | `huisstijl/document.mjs:15`, `huisstijl/mail.mjs:11` |
| Mail | Schrijft bijlagen van projectmail als record in `documenten` | `mail/projectbijlage.mjs:63` |
| Storingen en monitoring (Service) | `apparaat` en `apparaat_melding` leveren de kleur, de storingen en de meldingen zonder documentatie; tickets met bron `storing` | `werk/projectdoc.mjs:87-89`, `werk/projectdoc.mjs:466-490`, `werk/projectdoc.mjs:271-273` |
| Beveiliging (securitybot) | Het paneel Software in het apparaatprofiel roept `/api/projectdocsoftware/:id` aan; die tabel en route horen daar | `werk/scherm.js:1440-1448`, `werk/scherm.js:3123` |
| Werknemers en locatie | `sleutelHash` voor de sleutel van een Neryx-box | `neryx/doc.mjs:13`, `locatie/kern.mjs:58` |
| Mail (kluis) | `createVault` en het geheim `mail-sleutel` versleutelen de wachtwoorden | `werk/projectdoc.mjs:6-7`, `werk/projectdoc.mjs:48-56` |
| Facturen | `maakPdf`, `ASSETS` en `POPPINS` uit `factuur_pdf.mjs` | `werk/projectdoc.mjs:12`, `werk/projectdoc-rapport.mjs:9`, `werk/engineering.mjs:11` |
| Project-uitvoering (scope en voortgang) | Lezen een xlsx met `leesXlsx` uit `werk/engineering.mjs`, met een tabblad op naam; de toets van Voortgang gebruikt ook `maakXlsx` (PDO-37). Tot 21 december 2026 stond dit bij Projecten | `scope/scope.mjs:14`, `scope/scope.mjs:25`, `voortgang/routes.mjs:19`, `voortgang/routes.mjs:74`, `voortgang/toets.mjs:8` |
| Care | De CSS van het rapport komt uit `care/rapport.css` | `werk/projectdoc-rapport.mjs:11` |
| Sales | Een offerte hoort in Sales; koppelen als document wordt geweigerd | `documenten/routes.mjs:85`, `documenten/routes.mjs:95` |
| Geheimen en koppelingen | `drive.toegang` met de geheimen voor Drive; de sleutelscripts `sleutel-drive-lezen.mjs` en `sleutel-drive-docmap.mjs` | `server.mjs:215`, `server.mjs:1945`, `package.json:33`, `package.json:35` |
| Het scherm van Werk | `werk/scherm.js` (de schermen van deze module) en `werk/offline.js` (de wachtrij) | `werk/scherm.js:2297-3203`, `werk/offline.js:29-37` |
| Uitrol en bewaking | `scripts/neryx-box.mjs` staat in `scripts/` | `scripts/neryx-box.mjs:1` |
| Kantoorscherm, licenties, vraag DZT, klanten, beveiliging | Lezen `projectdoc` volgens de inventaris; niet onderzocht in deze module | [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md) |

## Extern

| Wat | Heen | Terug | Vindplaats |
|---|---|---|---|
| Google Drive API (`www.googleapis.com/drive/v3`), lezen | metadata en de inhoud of een export naar PDF van een gekoppeld document | bytes, type, `modifiedTime` | `documenten/routes.mjs:150-167` |
| Google Drive API, documentatiemap | zoeken, mappen maken, bestanden kopiëren onder de hoofdmap | ids | `docmap/docmap.mjs:30-63` |
| Neryx-box | de apparaten van één project (`GET /api/neryx/documentatie`) | een waarneming (`POST /api/neryx/waarneming`) | `server.mjs:1476-1481` |
| RustDesk | een link `rustdesk://<ID>` op het toestel | niets | `werk/scherm.js:2589-2593` |

## Claude (MCP)

| Tool | Wat | Vindplaats |
|---|---|---|
| `documentatie_lezen` | De documentatie in lagen, zonder login of wachtwoord | `urenmcp/mcp.mjs:1255` |
| `documentatie_bijwerken` | Plekken en apparaten in één keer | `urenmcp/mcp.mjs:1260` |
| `document_koppelen` | Een Drive-document koppelen | `urenmcp/mcp.mjs:1277` |
| `project_documenten` | De documenten van een project | `urenmcp/mcp.mjs:1285` |
| `document_bijwerken` | Status, versie of titel wijzigen | `urenmcp/mcp.mjs:1289` |

De tools staan in `urenmcp/mcp.mjs` (Team-MCP) en roepen de routes van deze module aan.
