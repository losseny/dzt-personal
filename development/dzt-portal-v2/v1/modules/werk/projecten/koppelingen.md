# Projecten: koppelingen

**Module:** [Projecten](projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

**Wat Projecten van andere modules gebruikt**

- **Service** (`werk/kern.mjs`, `werk/aanvulling.mjs`, `werk/dubbel.mjs`, `werk/partner.mjs`, `werk/spiegel.mjs`, `werk/support.mjs`, `werk/foto.mjs`, `werk/routes.mjs`; toewijzing volgens [indeling.md](../../../aanpak/indeling.md)): `KOLOMMEN`, `kolomVan`, `STANDAARD_FASES`, `PROJECTSOORTEN`, `soortVanOfferte`, `TEAM`, `blokkadesVan`, `ligtBij`, `urgentieSort`, `verdeel`, `amsterdam` (`werk/projecten.mjs:17`); de prompt en keuring van Vul aan met AI (`werk/projecten.mjs:18`); `geenDubbel` en `voegSamen` (`werk/projecten.mjs:24`); de partnerkoppeling (`werk/projecten.mjs:26`); de vlag `werk` (`werk/projecten.mjs:20`); `kennisVoor` (`werk/projecten.mjs:21`); foto's (`werk/projecten.mjs:19`). Wat `werk/overleg.mjs` van de kern gebruikt (`werk/overleg.mjs:14`, `werk/overleg.mjs:16`) en hoe zijn routes worden aangeboden (`maakWerkRoutes` met `toegang` en `schrijven`, `werk/routes.mjs:248`, `werk/routes.mjs:116-125`), hoort sinds 21 december 2026 binnen Service (SVC-61 tot en met SVC-64).
- **Werk-scherm** (`werk/scherm.js` als geheel, `werk/offline.js`, `werk/sw.js`, `werk/werk.html`): de router, de schil en offline; de schermen van Projecten staan in hetzelfde bestand (zie [offline en toestellen](offline-en-toestellen.md)).
- **Sales** (`sales.mjs`): `totalen` voor het nettobedrag van een offerte (`werk/projecten.mjs:13`, `werk/projecten.mjs:373`); `bijAkkoord` wordt aan Sales meegegeven (`server.mjs:923`); de kansen-kaart op de projectpagina (`kansenKaart`, `werk/scherm.js:721`, `werk/scherm.js:2114`).
- **Kantoor-motor** (`kantoor/linear.mjs`): `COLLEGAS`, de lijst van mogelijke leiders (`werk/projecten.mjs:14`, `werk/projecten.mjs:43-44`); `jsonUit` voor het antwoord van het model (`werk/projectnotitie.mjs:10`).
- **Geheimen en koppelingen** (`koppeling.mjs`): `NOTION_BRONNEN` voor de Notion-projecten (`werk/projecten.mjs:15`, `werk/projecttaken.mjs:15`).
- **Klus** (`klus/templates.mjs`): `fasesUitTemplate`, `naamVan`, `projectTemplateTekst`, `stappenUit` (`werk/projecten.mjs:16`).
- **Learning** (`learning/kennis.mjs`): `KENNIS_VLAG`, `bewaarKennis` (`werk/projecten.mjs:22`).
- **Push** (`push.mjs`): `stilUur`, `stuurPush` voor escaleren (`werk/projecten.mjs:25`).
- **Klanten** (`klanten/documenten.mjs`): `SOORTEN`, `ZICHTEN`, `magZichtSql`, `pdfUit` voor rapporten en een gedeelde PDF (`werk/projecten.mjs:27`); de klantkaart (`#klant/<id>`, `werk/scherm.js:2179`, `werk/scherm.js:2283`) en de PDF van een rapport via `/api/werkklant/:id/document` (`werk/scherm.js:3638`); de mail van de klant voor Vul aan met AI via `GET /api/klanten/:id/contact` (`server.mjs:1051`).
- **Licenties** (`licentie/licentie.mjs`): `careKleur`, `licentiesVan` en de kaart Licenties en Care Plus (`werk/projecten.mjs:29`, `werk/projecten.mjs:443`, `werk/scherm.js:4421-4430`).
- **Mail naar werk** (`mail/projectlog-regel.mjs`): `projectlogOngedaan` (`werk/projectlog.mjs:8`); het Uit mail-filter op het bord met `GET /api/mailronde` (`uitMail`, `werk/scherm.js:1912-1938`, alleen de eigenaar); `mail/weging.mjs` levert het model (`werk/projecten.mjs:258`).
- **Mail-kern**: het blok Mail op de projectpagina (`mailBlok`, `werk/scherm.js:3655`, `werk/scherm.js:2247`).
- **Notities** (`notities.mjs`): `meetingAanvullen` schrijft in `notitie` en `notitie_versie` zoals `notities.mjs` (`werk/projectnotitie.mjs:95-117`).
- **Achtergrond** (`achtergrond.mjs`): `wekNa` (`werk/projectnotitie.mjs:6`).
- **Factuur-PDF** (`factuur_pdf.mjs`): `maakPdf`, `ASSETS`, `POPPINS` (`werk/projectnotitie.mjs:11`, `werk/meetingrapport.mjs:4`). Het gebruik door `werk/engineering.mjs` (`werk/engineering.mjs:11`) staat sinds 21 december 2026 bij [Project-documenten](../project-documenten/koppelingen.md).
- **Agenda** (`agenda.mjs`): `leesAgenda` voor de regel uit de agenda (`server.mjs:2368`, `werk/projectauto.mjs:428`).
- **Uren**: de timer bovenaan het bord (`timerKaart`, `werk/scherm.js:281`, `werk/scherm.js:1980`); de uren per taak komen uit `projectstap_uur` die Uren schrijft (PRJ-30).
- **Project-documenten**: de documentatie (`#doc/<id>`), het blok Notitie staat op die pagina (`werk/scherm.js:2386`, `werk/scherm.js:2448`); Toepassen schrijft via `PUT /api/projectdocrij/:id` (`werk/scherm.js:4015`); de documentatiemap in Drive (`maakDocmap`, `werk/scherm.js:4406-4410`).
- **Project-uitvoering**: de blokken Voortgang, Reiskosten, Scope en Inkoop en de knoppen Oplevering, Pakbon en PO's op de projectpagina (`werk/scherm.js:2208-2210`, `werk/scherm.js:2247`); het opleverrapport leest `project_log.in_rapport` (PRJ-44).
- **Klantportaal** (Mijn DZT): de actiehouder bij de klant, opmerkingen voor de klant en gedeelde PDF's (PRJ-11, PRJ-22, PRJ-27).

**Wat andere modules van Projecten gebruiken**

- `projectStanden`: klantkaart en klantroute (`klanten/team.mjs:151`, `klanten/routes.mjs:313`); `voorOverzicht`: het overzicht (`dag/routes.mjs:906`); `IN_PORTAAL`: `notitie-dossier.mjs:31`, `verslag/verslag.mjs:27` (PRJ-55).
- `volgendNr`: `mail/mailronde.mjs:20`, `notitie-dossier.mjs:32`; `weg`: `notities.mjs:11`.
- `standenVan`: Teambord (`teambord/routes.mjs:23`); `naamWoorden`: Licenties (`licentie/licentie.mjs:26`).
- Verplaatst (21 december 2026): `werk/engineering.mjs` hoort bij Project-documenten. Dat Scope en Voortgang `leesXlsx` en `maakXlsx` eruit gebruiken (`scope/scope.mjs:14`, `voortgang/routes.mjs:19`), staat nu bij [Project-documenten](../project-documenten/koppelingen.md).
- `meetingHtml`: alleen `werk/projectnotitie.mjs:12`.
- `GET /api/projectaandacht`: het portaal (Home) en het dashboard per onderdeel (`portaal/portaal.js:196-201`, `sectie/sectie.mjs:67`).
- `GET /api/werkprojecten`: het portaal (`portaal/portaal.js:238`, `portaal/portaal.js:266`, `portaal/portaal.js:980`, `portaal/portaal.js:2241`); de knop Vraag update bij de radar op het portaal (`portaal/portaal.js:143`) roept `POST /api/werkupdate` aan en hoort sinds 21 december 2026 bij [Service](../service/koppelingen.md) (SVC-61).
- Mijn werk en Wie doet wat (Service) wijzigen projecttaken met `PUT /api/projectstappen/:id` (`werk/scherm.js:816`, `werk/scherm.js:1177`, `werk/scherm.js:3288`, `werk/scherm.js:3316`).
- De database-triggers voor de inbox en het taaknummer luisteren op `projectstap` (`migraties/1151-projectstap-enige-taak.sql:4`, `migraties/1164-projectstap-nummer-wacht-tags.sql:23-36`); de inbox-triggers zelf zijn niet gelezen.

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| Notion, database Projecttaken (sleutel `notion-cc`) | heen en terug: pagina's maken, bijwerken, op Weg zetten; wijzigingen lezen | `server.mjs:2065-2081`, `werk/projecttaken.mjs:170-236` |
| Google Agenda van de eigenaar | alleen lezen, 120 dagen vooruit | `werk/projectauto.mjs:332-341`, `server.mjs:2368` |
| Claude (CLI, model `sonnet`) | Vul aan met AI; de notitieverwerking via `vraagClaudeStroom` | `werk/projecten.mjs:258`, `server.mjs:2301` |
| Web push (VAPID) | escalatie naar de toestellen van wie de taak heeft | `werk/projecten.mjs:244-256` |
| Linear | alleen het archief in `werkitem` lezen voor de import; nooit schrijven | `werk/projecttaken.mjs:56-66`, `werk/projecten.mjs:7` |
| Google Drive | alleen een link naar de map (`drive_map_id`); geen verkeer vanuit deze module | `werk/projecten.mjs:518`, `werk/scherm.js:2045` |

## Claude (MCP)

De tools van de teamkoppeling roepen de routes van deze module aan met de rechten van de collega (`urenmcp/mcp.mjs`; namen uit [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md)):

| Tool | Route of functie | Vindplaats |
|---|---|---|
| `project_taken` | `GET /api/werkprojecten` en `GET /api/werkprojecten/:id` | `urenmcp/mcp.mjs:817-834`, tool `urenmcp/mcp.mjs:1179` |
| `taak_aanmaken` | `POST /api/werkprojecten/:id/stappen`, daarna `PUT /api/projectstappen/:id`; een taak met dezelfde bron en `extern_id` wordt bijgewerkt | `urenmcp/mcp.mjs:835-869`, tool `urenmcp/mcp.mjs:1186` |
| `taak_bijwerken` | `PUT /api/projectstappen/:id` | `urenmcp/mcp.mjs:870-889`, tool `urenmcp/mcp.mjs:1199` |
| `project_lezen` | `GET /api/werkprojecten/:id` | `urenmcp/mcp.mjs:702-718`, tool `urenmcp/mcp.mjs:1235` |
| `project_bijwerken` | `PUT /api/werkprojecten/:id`, `PUT /api/projectfases/:id`, `POST /api/projectfases/:id/af`, in één transactie | `urenmcp/mcp.mjs:719-740`, tool `urenmcp/mcp.mjs:1240` |
| `project_notitie` | `POST /api/projectlog/:id` met `viaClaude` | `urenmcp/mcp.mjs:741-751`, tool `urenmcp/mcp.mjs:1266` |
| `werk_lezen`, `werk_bijwerken`, `werk_opmerking` op een projecttaak | `GET /api/projectstappen?sleutel=`, `GET /api/projectstappen/:id/opmerkingen`, `PUT /api/projectstappen/:id`, `POST /api/projectstappen/:id/opmerkingen` | `urenmcp/mcp.mjs:240`, `urenmcp/mcp.mjs:555`, `urenmcp/mcp.mjs:581`, `urenmcp/mcp.mjs:664`; tools `urenmcp/mcp.mjs:1141-1165` |
| `project_status` | volgens `CLAUDE.md` (sectie "DZT Werk: projecten P3, de koppelingen") leest hij `projectStanden` via `GET /api/project` | `mcp-tools.mjs:325` `[alleen documentatie]`: de koppeling niet in de code nagelopen |

Welke tool precies welke regel in `urenmcp/mcp.mjs` gebruikt, is alleen aan de aanroepen gezien; de tooldefinities zijn niet helemaal gelezen.
