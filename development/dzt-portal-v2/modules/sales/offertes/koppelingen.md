# Offertes: koppelingen

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

### Wat deze module van een andere gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| `server` | `Fout`, `audit`, `eis`, `mag`, `tekst`, datum- en e-mailkeuring (`hulp.mjs`); het aansluiten van de routes, de sloten en `STATISCH`; `audit` en `openDb` (`db.mjs`) in het beheerscript van OFF-40 | `sales.mjs:19`, `producten.mjs:9`, `server.mjs:923-945`, `scripts/offerte-versie-samenvoegen.mjs:5-6` |
| `toetsen-en-poorten` | De SQL-poort keurt de SQL van het beheerscript van OFF-40; `htmlIs` en `htmlZet` staan in de nulmeting | `sql-poort.json:209-212` |
| `facturen` | `geld.mjs` (centen, btw, tekst); `BTW_BP` uit `facturen.mjs`; het scherm Factuur en `POST /api/facturen` achter de knop Factuur maken | `sales.mjs:20`, `termijnen.mjs:11-12`, `sales/schermen.js:915-919` |
| `kansen` | De tabel `deal` voor de kans van een offerte; `kans-<id>` als waarde | `sales.mjs:396-412`, `sales.mjs:728` |
| `geheimen-en-koppelingen` | `GET /api/notiondeals` (de keuzelijst van kansen) en `normaliseer` uit `koppeling.mjs` | `koppeling.mjs:160`, `sales.mjs:27`, `sales/schermen.js:296` |
| `klanten` | `voorstellen` (klantvoorstellen bij de import); `importKoppeling` (zeker domein, zekere kans) via `server.mjs:594` | `sales.mjs:28`, `sales.mjs:733`, `server.mjs:594`, `server.mjs:1690` |
| `mail-kern` | `volgConcept` (de Gmail-controle) en het Gmail-object met `concept`, `conceptBestaat`, `gekoppeld` | `sales.mjs:26`, `sales.mjs:363`, `sales.mjs:1212-1225` |
| `service` | `zelfdeProject` uit `werk/dubbel.mjs` bij akkoord | `sales.mjs:25`, `sales.mjs:296` |
| `projecten` | `bijAkkoord` uit `werk/projecten.mjs`: fases, leider en stappen bij akkoord | `server.mjs:98`, `server.mjs:923` |
| `care` | `careContract` (`POST /api/care`) bij akkoord; `GET /api/carerapporten` voor het team in het akkoordvenster | `server.mjs:924`, `sales/schermen.js:215` |
| `orders-en-po` | `maakInkooptaken` bij akkoord; `leesEstimates`, `vanEstimate`, `pdfTekst` uit `po/po.mjs` voor de Harvest-import; het scherm Orders in de Sales-schil | `sales.mjs:30-31`, `sales.mjs:341`, `sales/sales.js:87` |
| `klantportaal` | `webVan`, `webBesluitVoorAkkoord`, `bevestigWebBesluit`, `EIGEN_CONCEPT` uit `webofferte/webofferte.mjs`; de routes van de webpagina-kaart | `sales.mjs:32`, `sales/schermen.js:103-191` |
| `kantoor-hulp` | Het offertedossier (`GET/POST /api/offertes/:id/dossier`) en `dossierKaart`; `eigenDeel`, `klantVoorAanvraag`, `losIn`, `dagVan`, `plusWerkdagen`, `STREEF_NA` in het offerteconcept uit de mail | `kantoor/dossier.mjs:215-221`, `sales/schermen.js:2209`, `offerte-uit-mail.mjs:16-18` |
| `kantoor-motor` | `laadLeveranciers` na elke wijziging van leveranciers; `eigenaarIk` voor de taak uit de mail | `producten.mjs:10`, `server.mjs:1950` |
| `achtergrond-en-ai` | `elke` en de lijst `SOORT` voor de twee taken | `server.mjs:1949`, `server.mjs:2353`, `achtergrond.mjs:39`, `achtergrond.mjs:45` |
| `command` | De helpers die `sales/schermen.js` verwacht (`h`, `vul`, `api`, `toast`, `venster` …) uit `app.js` of `sales/sales.js`; `dzt-schil.js` voor de schil | `sales/schermen.js:3-4`, `sales/sales.html:9` |
| `notities` | `foto_verklein.py` (staat in de indeling bij `notities`) voor productfoto's en tekeningen | `producten.mjs:218` |

### Wat andere modules van deze gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| `kantoor-motor` | `openOffertes` als bron; `maakOfferte` stelt via `POST /api/offerteconcept` een concept op uit een leveranciersofferte | `kantoor/bronnen.mjs:11`, `kantoor/bronnen.mjs:316`, `server.mjs:1807-1816` |
| `assistent-en-gesprek` | MCP-tools `offerte_opstellen`, `offerte_producten`, `offerte_importeren` (`mcp.mjs`) en `offerte_akkoord`, `offerte_webversie` (`mcp-tools.mjs`) | `mcp.mjs:99`, `mcp.mjs:144`, `mcp.mjs:171`, `mcp-tools.mjs:372`, `mcp-tools.mjs:394` |
| `uren-mcp` | Tools `offerte_producten`, `offerte_opstellen`, `offerte_lezen`, `offerte_webversie_voorbereiden`, `offerte_webversie_publiceren`; leest `GET /api/conceptoffertes` | `urenmcp/mcp.mjs:1346-1389`, `urenmcp/mcp.mjs:253`, `urenmcp/mcp.mjs:1000-1001` |
| `orders-en-po`, `facturen`, `projecten`, `klanten`, `klantportaal` en andere | Lezen de tabel `offerte` (zie [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md), rij `offerte`) | `[onbekend]` per module, niet gelezen |
| `vandaag`, `klanten` | Tellen open offertes per klant (eigen query, niet `openOffertes`) | `klanten/routes.mjs:267`, `vandaag/dag.mjs:83` |

### Schermen van andere modules in de schermen van deze module

- `sales/schermen.js:989-2037`: Geld, Analyse, Amex, Facturen, Factuur, Inkoop en Care-contracten (modules `bank-en-amex`, `facturen`,
  `inkoop`, `care`).
- `sales/sales.js:87`: Orders uit `orders/scherm.js` (module `orders-en-po`); `sales/sales.js:90-101`: Bedrijf (module `bedrijf`);
  `sales/sales.js:106-147`: Licenties (module `project-uitvoering`).
- `sales/schermen.js:103-191`: de webpagina-kaart (module `klantportaal`, OFF-04).
- `sales/schermen.js:2209-2238`: de kaart Offertedossier (module `kantoor-hulp`), die niet wordt getoond (`sales/schermen.js:961`).

## Extern

| Dienst | Wat erheen en terug | Vindplaats |
|---|---|---|
| Gmail (via `gmail.mjs`) | Een concept met de PDF als bijlage; lezen of het concept nog bestaat en of de PDF in Verzonden staat. Nooit versturen | `sales.mjs:1225`, `sales.mjs:1221`, `sales.mjs:363` |
| Harvest | Alleen lezen: estimates voor de import | `sales.mjs:603-640` |
| Notion | Alleen lezen: de productcatalogus (OFF-36, niet meer aangeroepen); kansen via `koppeling.mjs` | `producten-notion.mjs:58-67` |
| Websites van fabrikanten | Een productfoto ophalen via https | `producten.mjs:240-253` |
| Claude (model) | Het offerteconcept uit de mail: alleen de catalogus zonder prijzen, de lessen en de mail | `server.mjs:1951`, `offerte-uit-mail.mjs:28-52` |
| Chrome headless en Python (PyMuPDF) op de machine | PDF bouwen, PDF lezen, foto's verkleinen, voorwaarden maken | `offerte_pdf.py:39-47`, `offerte_lees.py`, `producten.mjs:216-226`, `voorwaarden/maak.py:70-71` |

## Claude (MCP)

De tools staan in andere modules (zie hierboven). Wat ze in deze module raken: `POST /api/offerteconcept`, `POST /api/offertes/:id/pdf`,
`GET /api/producten`, `POST /api/offertevoorbeeld`, `POST /api/offerteimport`, `POST /api/offertes/:id/status` (alleen akkoord, als de
eigenaar), `GET /api/conceptoffertes` en `GET /api/conceptoffertes/:id` (`mcp.mjs:137`, `mcp.mjs:139`, `mcp.mjs:150`, `mcp-tools.mjs:383`, `urenmcp/mcp.mjs:253`). Het
agent-account op afstand heeft sinds 18 december 2026 alleen `POST /api/offertes/:id/web` (`server.mjs:386-388`).
