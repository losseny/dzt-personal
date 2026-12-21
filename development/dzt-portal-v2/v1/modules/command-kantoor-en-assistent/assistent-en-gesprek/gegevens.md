# Assistent en gesprek: gegevens

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `gespreknotitie` | Wat een gesprek vastlegde: gebruiker, onderwerp, besluiten en vervolg (jsonb-lijsten van hooguit 20), tijd. De runtime mag niet wijzigen of wissen | `migraties/951-scherm.sql:6-13`, `migraties/951-scherm.sql:23-25` | geschreven en gelezen door `scherm/routes.mjs:147`, `scherm/routes.mjs:161`, `scherm/routes.mjs:166` |
| `gebruiker` | De rij van het agent-account (rol `agent`, begint inactief) en de naam van de vrager bij de open vragen | `migraties/001-basis.sql`; het agent-account en de rol in `migraties/951-scherm.sql:19-21` | gelezen door `server.mjs:492-493`, `vraagdzt/vraag.mjs:172` |
| `vraagdzt_vraag` | Eén rij per vraag aan Vraag DZT: vraag (2 tot 1000 tekens), laag, treffers (soort en id), regels in de schaduw, duur in ms, id van de AI-vraag, duim en reden | `migraties/1344-vraagdzt.sql:14-28` | geschreven door `vraagdzt/vraag.mjs:125`, `vraagdzt/vraag.mjs:145`, `vraagdzt/vraag.mjs:25`; gelezen door `vraagdzt/vraag.mjs:133`, `vraagdzt/vraag.mjs:165-173`, `vraagdzt/vraag.mjs:244` |
| `vraag` | Vragen aan de oudere Vraag DZT van oktober: gebruiker, rol, stand, vraag (4 tot 1000 tekens), antwoord (hooguit 8000), code (hooguit 60), tijd; met rijbeveiliging: lezen de vrager of `learning.eigenaar()`, toevoegen en bijwerken alleen de eigen rij | `migraties/1016-vraag.sql:4-19` | geschreven door `kantoor/vraag.mjs:169`, `kantoor/vraag.mjs:140`, `kantoor/vraag.mjs:173`; gelezen door `kantoor/vraag.mjs:144-145`, `kantoor/vraag.mjs:155-156`, `kantoor/vraag.mjs:167` (ASS-50) en door het beheerscript `scripts/vraag.mjs:11` (ASS-49), dat alleen id, rol, stand, code, de lengtes en de tijd leest |
| `kennis_item` | Kennisartikelen; deze module gebruikt de soorten Snelantwoord en Beslisboom en de kolom `regel_aan` | `migraties/1008-kennisbank.sql`; `regel_aan` en de zaairegels in `migraties/1344-vraagdzt.sql:30`, `migraties/1344-vraagdzt.sql:38-197` | gelezen door `vraagdzt/vraag.mjs:104`, `vraagdzt/vraag.mjs:165`, `vraagdzt/vraag.mjs:183`, `vraagdzt/vraag.mjs:195`; geschreven door `vraagdzt/vraag.mjs:186` |
| `kennis_vraag` | Vragen aan Vraag de kennisbank; deze module leest het laatste id en zet de duim | `migraties/1009-kennisbank-vraag.sql`; `duim` in `migraties/1344-vraagdzt.sql:32` | `vraagdzt/vraag.mjs:27`, `vraagdzt/vraag.mjs:143` |
| `werk_troubleshoot` | Vragen van Troubleshoot; deze module zet alleen de duim | `migraties/1336-troubleshoot.sql`; `duim` in `migraties/1344-vraagdzt.sql:31` | `vraagdzt/vraag.mjs:26` |
| `instelling` | De sleutel `vraagdzt` met `{ stand }`; de sleutel `vraag_team` met `{ stand }` van de oudere Vraag DZT | `migraties/011-facturen.sql`; de rij `vraagdzt` in `migraties/1344-vraagdzt.sql:34`; de rij `vraag_team` in `migraties/1016-vraag.sql:21`, op `uit` gezet in `migraties/1344-vraagdzt.sql:35` | `vraagdzt`: gelezen door `vraagdzt/vraag.mjs:55`, geschreven door het commando `vraagdzt/vraag.mjs:241`; `vraag_team`: geschreven door `scripts/vraag.mjs:9`, gelezen door `scripts/vraag.mjs:14` en `kantoor/vraag.mjs:109` |
| `klant` | Klanten; gelezen voor `GET /api/project` en de projectkaart van Vraag DZT | `migraties/001-basis.sql` | `scherm/routes.mjs:59-60`, `scherm/routes.mjs:115`, `vraagdzt/vraag.mjs:87` |
| `offerte` | Offertes; gelezen voor `GET /api/project` en de offertekaart | `migraties/001-basis.sql` | `scherm/routes.mjs:113`, `scherm/routes.mjs:117`, `vraagdzt/vraag.mjs:88` |
| `project` | Projecten; gelezen voor de kaarten van Vraag DZT | `migraties/001-basis.sql` | `vraagdzt/vraag.mjs:87-91` |
| `mail_threads`, `mail_messages`, `mailbox_grants` | Mailgesprekken en berichten van DZT Mail en wie bij een mailbox mag | `migraties/101-mail-basis.sql` | `scherm/routes.mjs:99-106` |
| `werkitem`, `werk_alias` | Tickets en hun oude sleutels | `migraties/1020-werk.sql` | `vraagdzt/vraag.mjs:77`, `vraagdzt/vraag.mjs:207`, `vraagdzt/vraag.mjs:220-225` |
| `projectdoc_kabel` | Kabels uit de projectdocumentatie | `migraties/1189-klantportaal.sql` | `vraagdzt/vraag.mjs:90-91` |
| `product` | Producten | `migraties/013-producten.sql` | `vraagdzt/vraag.mjs:92` |
| `apparaat`, `apparaat_melding` | Apparaten uit storingen en hun meldingen | `migraties/1135-storingen.sql` | `vraagdzt/vraag.mjs:209`, `vraagdzt/vraag.mjs:213-214` |
| `audit_event` | De audit (via `audit` uit `hulp.mjs`) | `migraties/004-audit-en-idempotentie.sql` | geschreven door `scherm/routes.mjs:168`, `vraagdzt/vraag.mjs:187` |

De migraties zijn gevonden via [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md). Migratie 1016 is helemaal gelezen. Van de migraties 001, 004, 011, 013, 101, 1008, 1009, 1020, 1135, 1189 en 1336 zijn alleen de regels gebruikt die deze module raakt; ze zijn niet helemaal gelezen.

## Zonder tabel

- De assistent-API (DZT OS) heeft geen tabel en geen migratie: sessies, beurten, voorstellen, de audit en de tellers staan in het geheugen (`assistent/api.mjs:6`, `assistent/api.mjs:59-62`).
- De briefing onthoudt per gebruiker in het geheugen (`assistent/briefing.mjs:185`).
- Het scherm-kanaal bewaart de open verbindingen en de laatste opdracht in het geheugen (`scherm/routes.mjs:31-32`).
- De koppeling op afstand telt verzoeken in het geheugen (`mcp-http.mjs:34`).

## Eenheden en vaste afspraken

- Tijden als ISO-tekst; "vandaag" is de dag in `Europe/Amsterdam` (`assistent/briefing.mjs:22`, `scherm/routes.mjs:148`).
- Ids in de assistent-API: `ses_`, `prp_`, `trn_`, `req_` plus willekeurige tekens (`assistent/api.mjs:37`); in de briefing een korte hash met `evt_` of `sig_` (`assistent/briefing.mjs:18`).
- De duur van een vraag aan Vraag DZT in milliseconden (`vraagdzt/vraag.mjs:126`).
- Id van een kennisartikel: 32 hex-tekens (`notion_id`, `vraagdzt/vraag.mjs:138`, `vraagdzt/vraag.mjs:182`).
- Bedragen in de tools van de lokale koppeling in hele centen als tekst (`mcp.mjs:98`).
